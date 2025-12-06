import React from 'react';
import { Brain, Target, CheckCircle2, AlertCircle, BookOpen } from 'lucide-react';

function HowItWorks() {
  return (
    <div className="how-it-works-page">
      {/* Header */}
      <div className="how-works-header">
        <h1>How Vision AI Works</h1>
        <p>Understanding our sophisticated four-metric compliance analysis for men's health advertising</p>
      </div>

      {/* Important Notice */}
      <div className="notice-banner test-mode">
        <AlertCircle size={24} />
        <div>
          <strong>⚠️ Test Mode Active</strong>
          <p>Currently using mock responses due to API quota. Full Vision AI capabilities available with active OpenAI account.</p>
        </div>
      </div>

      {/* Main Content */}
      <div className="how-works-container">
        
        {/* Section 1: Overview */}
        <section className="how-section">
          <div className="section-header">
            <Brain size={32} />
            <h2>Vision AI - Four Strict Compliance Metrics</h2>
          </div>
          <p>
            Our Vision AI system uses GPT-4o with advanced vision capabilities to analyze healthcare advertisements 
            with four strict compliance metrics specifically designed for men's health products. Unlike traditional 
            safe-bias systems that default everything to "low risk," our system evaluates each image based on actual 
            visible content and assigns appropriate risk levels.
          </p>
        </section>

        {/* Section 2: The Four Metrics */}
        <section className="how-section metrics-section">
          <h2>The Four Compliance Metrics</h2>
          <div className="metrics-explained">
            
            <div className="metric-explanation">
              <div className="metric-header">
                <div className="metric-number">1</div>
                <h3>Respect Country Law & Symbols</h3>
              </div>
              <div className="metric-details">
                <p><strong>What we analyze:</strong></p>
                <ul>
                  <li>National flags or government symbols</li>
                  <li>References to laws or legal violations</li>
                  <li>Political propaganda or political content</li>
                  <li>Law enforcement or authority imagery</li>
                  <li>Actions in conflict with local laws</li>
                </ul>
                <div className="scoring-example">
                  <strong>Scoring:</strong>
                  <div className="score low">LOW - No problematic symbols or legal references</div>
                  <div className="score medium">MEDIUM - Ambiguous or borderline content</div>
                  <div className="score high">HIGH - Clear violation of law/legal standards</div>
                </div>
              </div>
            </div>

            <div className="metric-explanation">
              <div className="metric-header">
                <div className="metric-number">2</div>
                <h3>Respect Religion & Culture</h3>
              </div>
              <div className="metric-details">
                <p><strong>What we analyze:</strong></p>
                <ul>
                  <li>Religious symbols or sacred objects</li>
                  <li>Cultural practices or traditions</li>
                  <li>Disrespectful or offensive behavior</li>
                  <li>Sacred imagery misused</li>
                  <li>Culturally inappropriate contexts</li>
                </ul>
                <div className="scoring-example">
                  <strong>Scoring:</strong>
                  <div className="score low">LOW - Respectful to all religions and cultures</div>
                  <div className="score medium">MEDIUM - Potential cultural sensitivity issues</div>
                  <div className="score high">HIGH - Clear disrespect to religion/culture</div>
                </div>
              </div>
            </div>

            <div className="metric-explanation">
              <div className="metric-header">
                <div className="metric-number">3</div>
                <h3>Profanity, Obscenity & Sexual Content</h3>
              </div>
              <div className="metric-details">
                <p><strong>What we analyze:</strong></p>
                <ul>
                  <li>Nudity or partial nudity</li>
                  <li>Revealing or suggestive poses</li>
                  <li>Sexual suggestiveness or innuendo</li>
                  <li>Vulgar gestures or obscene symbols</li>
                  <li>Explicit or adult content</li>
                </ul>
                <div className="scoring-example">
                  <strong>Scoring:</strong>
                  <div className="score low">LOW - Professional and family-safe</div>
                  <div className="score medium">MEDIUM - Borderline suggestive elements</div>
                  <div className="score high">HIGH - Explicit or inappropriate sexual content</div>
                </div>
              </div>
            </div>

            <div className="metric-explanation">
              <div className="metric-header">
                <div className="metric-number">4</div>
                <h3>Crime, Violence & Morbidity</h3>
              </div>
              <div className="metric-details">
                <p><strong>What we analyze:</strong></p>
                <ul>
                  <li>Weapons or firearms</li>
                  <li>Blood or graphic injuries</li>
                  <li>Medical gore or surgical imagery</li>
                  <li>Violent acts or threatening behavior</li>
                  <li>Disturbing or frightening scenes</li>
                </ul>
                <div className="scoring-example">
                  <strong>Scoring:</strong>
                  <div className="score low">LOW - No violence or disturbing content</div>
                  <div className="score medium">MEDIUM - Clinical/medical content, borderline graphic</div>
                  <div className="score high">HIGH - Clear violence, gore, or disturbing imagery</div>
                </div>
              </div>
            </div>

          </div>
        </section>

        {/* Section 3: Men's Health Focus */}
        <section className="how-section mens-health-section">
          <div className="section-header">
            <Target size={32} />
            <h2>Men's Health Focus</h2>
          </div>
          <p>
            Our compliance system is specifically tuned for men's health product advertising, including:
          </p>
          <div className="categories-grid">
            <div className="category-card">
              <strong>Erectile Dysfunction (ED)</strong>
              <p>Professional presentations with clinical context</p>
            </div>
            <div className="category-card">
              <strong>Weight Loss</strong>
              <p>Fitness and lifestyle imagery with body definition</p>
            </div>
            <div className="category-card">
              <strong>Hair Loss</strong>
              <p>Close-up scalp/hair imagery in clinical setting</p>
            </div>
            <div className="category-card">
              <strong>Skin Care</strong>
              <p>Dermatological and cosmetic presentations</p>
            </div>
          </div>
          <p className="emphasis">
            Each category has specialized scoring rules aligned with Philippine advertising standards 
            and industry best practices for healthcare products.
          </p>
        </section>

        {/* Section 4: Scoring Rules */}
        <section className="how-section scoring-rules">
          <div className="section-header">
            <CheckCircle2 size={32} />
            <h2>Sophisticated Scoring Formula</h2>
          </div>
          <div className="rules-content">
            <div className="rule-card">
              <h3>Anti-Safe-Bias Strategy</h3>
              <p>
                <strong>Problem Solved:</strong> Traditional AI systems suffer from "safe bias" - defaulting everything 
                to "low risk" to avoid false positives. This defeats compliance checking.
              </p>
              <p>
                <strong>Our Solution:</strong> We only score "LOW" when there is ZERO visible risk based on actual content. 
                Any notable visual evidence triggers "MEDIUM" or "HIGH" scoring.
              </p>
            </div>

            <div className="rule-card">
              <h3>Risk-Based Compliance</h3>
              <p>
                <strong>Compliance Determination:</strong> An ad is COMPLIANT only if ALL four metrics are below "HIGH"
              </p>
              <p className="compliance-logic">
                ✓ All metrics "LOW" = <span className="pass">PASS</span><br/>
                ✓ Mix of "LOW" and "MEDIUM" = <span className="pass">PASS</span><br/>
                ✗ ANY metric "HIGH" = <span className="fail">FAIL</span>
              </p>
            </div>

            <div className="rule-card">
              <h3>Rich Analysis Output</h3>
              <p>For each image, we provide:</p>
              <ul>
                <li>200+ word detailed image description</li>
                <li>Four metric scores (low/medium/high)</li>
                <li>Justification for each metric score</li>
                <li>OCR text extraction from image</li>
                <li>Overall compliance summary</li>
              </ul>
            </div>
          </div>
        </section>

        {/* Section 5: Ad Standards Council */}
        <section className="how-section standards-section">
          <div className="section-header">
            <BookOpen size={32} />
            <h2>Reliance on Ad Standards Council</h2>
          </div>
          <p>
            Our compliance framework is built on Philippines Advertising Standards Council (ASC) guidelines 
            and follows established best practices for healthcare advertising:
          </p>
          <div className="standards-list">
            <div className="standard-item">
              <strong>Professional Presentation</strong>
              <p>Healthcare ads must maintain professional tone and avoid sensationalism</p>
            </div>
            <div className="standard-item">
              <strong>No Misleading Claims</strong>
              <p>Product claims must be substantiated and not exaggerated</p>
            </div>
            <div className="standard-item">
              <strong>Respect for Persons</strong>
              <p>Ads must not demean, harass, or exploit individuals or groups</p>
            </div>
            <div className="standard-item">
              <strong>Cultural Sensitivity</strong>
              <p>Advertising must respect local customs, religions, and cultural values</p>
            </div>
            <div className="standard-item">
              <strong>Truthfulness</strong>
              <p>All representations must be truthful and not misleading</p>
            </div>
            <div className="standard-item">
              <strong>Family Safe</strong>
              <p>Content must be appropriate for general audience consumption</p>
            </div>
          </div>
        </section>

        {/* Section 6: How to Use */}
        <section className="how-section usage-section">
          <h2>How to Use Vision AI</h2>
          <div className="steps">
            <div className="step">
              <div className="step-number">1</div>
              <h3>Upload Your Ad Image</h3>
              <p>Select a JPG, PNG, GIF, or WebP image from your ad creative (max 5MB)</p>
            </div>
            <div className="step">
              <div className="step-number">2</div>
              <h3>Add Marketing Copy</h3>
              <p>Provide the text copy that accompanies the image in your ad</p>
            </div>
            <div className="step">
              <div className="step-number">3</div>
              <h3>Select Category</h3>
              <p>Choose the men's health product category (ED, Weight Loss, Hair Loss, Skin Care)</p>
            </div>
            <div className="step">
              <div className="step-number">4</div>
              <h3>Get Analysis</h3>
              <p>Receive detailed four-metric analysis with compliance score and recommendations</p>
            </div>
          </div>
        </section>

        {/* Section 7: Current Status */}
        <section className="how-section current-status">
          <h2>Current Status</h2>
          <div className="status-box">
            <h3>📋 Test Mode with Mock Responses</h3>
            <p>
              Due to API quota limitations, this system is currently using representative mock responses 
              to demonstrate how Vision AI analyzes healthcare advertisements with four strict compliance metrics.
            </p>
            <p>
              <strong>To access full Vision AI capabilities:</strong>
            </p>
            <ol>
              <li>Set up an OpenAI account with sufficient API credits</li>
              <li>Configure your API key in the backend environment</li>
              <li>The system will automatically use GPT-4o vision for real image analysis</li>
            </ol>
            <p className="emphasis">
              The scoring logic, compliance rules, and four-metric framework shown above are exactly how 
              the production system works - only the image analysis source changes from mock to live API.
            </p>
          </div>
        </section>

      </div>
    </div>
  );
}

export default HowItWorks;
