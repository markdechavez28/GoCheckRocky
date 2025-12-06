from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import os
import sys
import base64
from pathlib import Path

# Add backend directory to path
sys.path.insert(0, str(Path(__file__).parent))

from models import AdSubmission, BatchSubmission, Platform, ProductCategory, ComplianceReport
from compliance_engine import ComplianceGate


# Initialize compliance engine
compliance_gate = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global compliance_gate
    compliance_gate = ComplianceGate()
    yield
    # Shutdown


app = FastAPI(
    title="Healthcare Ad Compliance Gate",
    description="AI-powered compliance checking for healthcare ads",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    """API health check"""
    return {
        "status": "online",
        "service": "Healthcare Ad Compliance Gate",
        "version": "1.0.0"
    }


@app.post("/api/check-ad")
async def check_ad(
    marketing_copy: str = Form(...),
    platform: Platform = Form(...),
    product_category: ProductCategory = Form(...),
    image: UploadFile = File(None)
):
    """
    Check a single ad submission for compliance
    
    IMPORTANT: Image upload is now OPTIONAL
    
    Args:
        marketing_copy: The ad text to check (required)
        platform: Target platform (required) - META, FACEBOOK, INSTAGRAM, GOOGLE_ADS, TIKTOK
        product_category: Product category (required) - ED, WEIGHT_LOSS, HAIR_LOSS, SKIN_CARE
        image: Image file to analyze (OPTIONAL - upload to analyze visual content)
    
    Returns:
        ComplianceReport with violations and recommendations
    """
    try:
        # Image validation (optional file)
        if not image:
            # Text-only analysis - no image provided
            submission = AdSubmission(
                marketing_copy=marketing_copy,
                image_url=None,
                platform=platform,
                product_category=product_category
            )
            report = compliance_gate.check_submission(submission)
            return report
        
        # Validate file size (max 5MB)
        contents = await image.read()
        if len(contents) > 5 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="Image file exceeds maximum size of 5MB"
            )
        
        # Validate image format
        supported_types = {'image/jpeg', 'image/png', 'image/gif', 'image/webp'}
        ext = Path(image.filename).suffix.lower()
        
        if image.content_type and image.content_type not in supported_types:
            raise HTTPException(
                status_code=415,
                detail=f"Unsupported image format: {image.content_type}. Supported: JPG, PNG, GIF, WebP"
            )
        
        # Convert to base64 for vision API
        image_data = base64.b64encode(contents).decode('utf-8')
        
        # Detect image format from content-type or file extension
        if image.content_type and image.content_type in supported_types:
            image_media_type = image.content_type
        else:
            media_types = {
                '.jpg': 'image/jpeg',
                '.jpeg': 'image/jpeg',
                '.png': 'image/png',
                '.gif': 'image/gif',
                '.webp': 'image/webp'
            }
            image_media_type = media_types.get(ext, 'image/jpeg')
        
        # Create submission (image_url not used anymore)
        submission = AdSubmission(
            marketing_copy=marketing_copy,
            image_url=None,
            platform=platform,
            product_category=product_category
        )
        
        # Check submission with file upload image data
        report = compliance_gate.check_submission(
            submission,
            image_data=image_data,
            image_media_type=image_media_type
        )
        return report
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error processing image: {str(e)}")


@app.post("/api/check-batch")
async def check_batch(
    batch_name: str = Form(...),
    files: list[UploadFile] = File(...)
):
    """
    Check multiple ads in batch with file uploads
    
    IMPORTANT: Images must be uploaded as files (no URL support)
    
    Args:
        batch_name: Name for this batch of ads
        files: List of image files to analyze (REQUIRED)
    
    Returns:
        Batch results with reports for each image analyzed
    """
    try:
        if not files or len(files) == 0:
            raise HTTPException(
                status_code=400,
                detail="At least one image file is required for batch processing. Upload image files (JPG, PNG, GIF, or WebP)."
            )
        
        results = []
        
        for file in files:
            try:
                # Validate file size (max 5MB per image)
                contents = await file.read()
                if len(contents) > 5 * 1024 * 1024:
                    results.append({
                        "filename": file.filename,
                        "status": "ERROR",
                        "error": "Image exceeds 5MB limit"
                    })
                    continue
                
                # Validate image format
                supported_types = {'image/jpeg', 'image/png', 'image/gif', 'image/webp'}
                ext = Path(file.filename).suffix.lower()
                
                if file.content_type and file.content_type not in supported_types:
                    results.append({
                        "filename": file.filename,
                        "status": "ERROR",
                        "error": f"Unsupported format: {file.content_type}"
                    })
                    continue
                
                # Convert to base64
                image_data = base64.b64encode(contents).decode('utf-8')
                
                # Detect MIME type
                if file.content_type and file.content_type in supported_types:
                    image_media_type = file.content_type
                else:
                    media_types = {
                        '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
                        '.png': 'image/png', '.gif': 'image/gif',
                        '.webp': 'image/webp'
                    }
                    image_media_type = media_types.get(ext, 'image/jpeg')
                
                # Parse filename for metadata (optional)
                name_parts = Path(file.filename).stem.split('.')
                
                # Create minimal submission
                submission = AdSubmission(
                    marketing_copy=name_parts[0] if len(name_parts) > 0 else "Batch submission",
                    image_url=None,
                    platform=Platform(name_parts[1]) if len(name_parts) > 1 else Platform.META,
                    product_category=ProductCategory(name_parts[2]) if len(name_parts) > 2 else ProductCategory.ED
                )
                
                # Check submission
                report = compliance_gate.check_submission(
                    submission,
                    image_data=image_data,
                    image_media_type=image_media_type
                )
                
                results.append({
                    "filename": file.filename,
                    "status": "SUCCESS",
                    "report": report
                })
                
            except ValueError as e:
                results.append({
                    "filename": file.filename,
                    "status": "ERROR",
                    "error": f"Invalid filename format or enum value: {str(e)}"
                })
            except Exception as e:
                results.append({
                    "filename": file.filename,
                    "status": "ERROR",
                    "error": str(e)
                })
        
        # Summary stats
        success_count = sum(1 for r in results if r.get("status") == "SUCCESS")
        error_count = sum(1 for r in results if r.get("status") == "ERROR")
        
        return {
            "batch_name": batch_name,
            "total_files": len(files),
            "successful": success_count,
            "errors": error_count,
            "results": results
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Batch processing error: {str(e)}")


@app.get("/api/analytics")
async def get_analytics():
    """
    Get compliance analytics
    
    Returns:
        Analytics data including submission counts and violation trends
    """
    try:
        analytics = compliance_gate.get_analytics()
        return {
            "status": "success",
            "data": analytics
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/policies")
async def get_policies():
    """
    Get all active compliance policies
    
    Returns:
        Policy database
    """
    try:
        policies = compliance_gate.policy_engine.policies
        return {
            "status": "success",
            "policies": policies
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/platforms")
async def get_platforms():
    """Get supported platforms"""
    return {
        "platforms": [
            {"id": "META", "name": "Meta/Facebook", "strictness": 10},
            {"id": "FACEBOOK", "name": "Facebook", "strictness": 10},
            {"id": "INSTAGRAM", "name": "Instagram", "strictness": 9},
            {"id": "GOOGLE_ADS", "name": "Google Ads", "strictness": 8},
            {"id": "TIKTOK", "name": "TikTok", "strictness": 8}
        ]
    }


@app.get("/api/product-categories")
async def get_product_categories():
    """Get supported product categories from policies"""
    try:
        if not compliance_gate:
            return {"categories": [], "error": "compliance_gate not initialized"}
        
        if not compliance_gate.policy_engine:
            return {"categories": [], "error": "policy_engine not initialized"}
        
        policies = compliance_gate.policy_engine.policies
        if not policies:
            return {"categories": [], "error": "policies is None"}
        
        categories = policies.get('product_categories', [])
        return {
            "categories": [
                {
                    "id": cat.get("id"),
                    "name": cat.get("name"),
                    "sensitivity": cat.get("sensitivity_level"),
                    "philippines_note": cat.get("philippines_note")
                }
                for cat in categories
            ]
        }
    except Exception as e:
        import traceback
        error_msg = f"{str(e)}\n{traceback.format_exc()}"
        print(f"ERROR in get_product_categories: {error_msg}")
        return {
            "categories": [
                {"id": "ED", "name": "Erectile Dysfunction", "sensitivity": "HIGH"},
                {"id": "WEIGHT_LOSS", "name": "Weight Loss", "sensitivity": "HIGH"},
                {"id": "HAIR_LOSS", "name": "Hair Loss", "sensitivity": "MEDIUM"},
                {"id": "SKIN_CARE", "name": "Skin Care", "sensitivity": "MEDIUM"}
            ],
            "error": error_msg
        }


@app.post("/api/submission/{submission_id}")
async def get_submission(submission_id: str):
    """Retrieve a previous submission by ID"""
    try:
        # This would fetch from database in production
        return {"submission_id": submission_id, "status": "not implemented"}
    except Exception as e:
        raise HTTPException(status_code=404, detail="Submission not found")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
