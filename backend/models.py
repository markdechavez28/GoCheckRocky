from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, HttpUrl
from enum import Enum


class Platform(str, Enum):
    META = "META"
    FACEBOOK = "FACEBOOK"
    INSTAGRAM = "INSTAGRAM"
    GOOGLE_ADS = "GOOGLE_ADS"
    TIKTOK = "TIKTOK"


class ProductCategory(str, Enum):
    ED = "ED"
    WEIGHT_LOSS = "WEIGHT_LOSS"
    HAIR_LOSS = "HAIR_LOSS"
    SKIN_CARE = "SKIN_CARE"
    MUSCLE_BUILDING = "MUSCLE_BUILDING"
    PROSTATE_HEALTH = "PROSTATE_HEALTH"
    ANTI_AGING_MEN = "ANTI_AGING_MEN"
    SEXUAL_WELLNESS = "SEXUAL_WELLNESS"
    SPERM_HEALTH = "SPERM_HEALTH"


class Severity(str, Enum):
    CRITICAL = "CRITICAL"
    WARNING = "WARNING"
    INFO = "INFO"


class Violation(BaseModel):
    """JSON schema for individual violations"""
    id: str
    severity: Severity
    category: str
    policy_reference: str
    offending_text: Optional[str] = None
    violation_description: str
    suggested_fix: str
    confidence: float  # 0.0 - 1.0
    line_number: Optional[int] = None


class ComplianceReport(BaseModel):
    """Complete compliance report"""
    submission_id: str
    timestamp: datetime
    platform: Platform
    product_category: ProductCategory
    compliance_score: float  # 0-100
    status: str  # "PASS", "FAIL", "REVIEW"
    violations: List[Violation]
    text_summary: str
    image_analysis: Optional[dict] = None
    recommended_actions: List[str]


class AdSubmission(BaseModel):
    """Input form for ad submission"""
    marketing_copy: str
    image_url: Optional[HttpUrl] = None
    platform: Platform
    product_category: ProductCategory
    batch_id: Optional[str] = None


class BatchSubmission(BaseModel):
    """Batch processing request"""
    submissions: List[AdSubmission]
    name: str


class AnalyticsData(BaseModel):
    """Analytics summary"""
    total_submissions: int
    passed: int
    failed: int
    under_review: int
    most_common_violations: dict
    violation_trends: dict
