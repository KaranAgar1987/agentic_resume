"""Profile routes for serving resume data and photo."""
from fastapi import APIRouter, HTTPException
from fastapi.responses import Response, FileResponse
from pathlib import Path
import os
from app.config import settings
from ingestion.resume_parser import ResumeParser

router = APIRouter(prefix="/api/profile", tags=["profile"])


@router.get("")
async def get_profile():
    """
    Get high-level profile information.
    
    Returns:
        Profile data including name, title, summary, contact info
    """
    try:
        # Parse resume to get profile data
        resume_path = Path(settings.chroma_db_path).parent.parent / "data" / "resume" / "Karan_Agarwal_Test_Architect_SVP.docx"
        
        if not resume_path.exists():
            # Return default data if resume not found
            return {
                "name": "Karan Agarwal",
                "title": "Senior Test Architect & Quality Engineering Leader",
                "location": "Gurgaon, India",
                "email": "karan_2k05@yahoo.com",
                "linkedin": "linkedin.com/in/karan-agarwal-1a44842b",
                "summary": "Senior Test Architect with over 1.5 decades of experience in designing and managing complex, enterprise-scale quality transformations for tier-1 banking and financial services organizations.",
            }
        
        parser = ResumeParser()
        parsed_data = parser.parse(str(resume_path))
        
        # Extract profile information
        summary = parsed_data.get('summary', '')
        if isinstance(summary, list) and summary:
            summary = summary[0]
        
        # Extract contact info from full text
        full_text = parsed_data.get('full_text', '')
        email = 'karan_2k05@yahoo.com'  # Default, can be extracted from text
        linkedin = 'linkedin.com/in/karan-agarwal-1a44842b'  # Default
        
        # Try to extract from text
        import re
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', full_text)
        if email_match:
            email = email_match.group()
        
        linkedin_match = re.search(r'linkedin\.com/in/[\w-]+', full_text, re.IGNORECASE)
        if linkedin_match:
            linkedin = linkedin_match.group()
        
        return {
            "name": "Karan Agarwal",
            "title": "Senior Test Architect & Quality Engineering Leader | CKAD",
            "location": "Gurgaon, India 122101",
            "email": email,
            "linkedin": linkedin,
            "summary": summary if summary else "Senior Test Architect with over 1.5 decades of experience in designing and managing complex, enterprise-scale quality transformations for tier-1 banking and financial services organizations.",
        }
    
    except Exception as e:
        # Return default data on error
        return {
            "name": "Karan Agarwal",
            "title": "Senior Test Architect & Quality Engineering Leader",
            "location": "Gurgaon, India",
            "email": "karan_2k05@yahoo.com",
            "linkedin": "linkedin.com/in/karan-agarwal-1a44842b",
            "summary": "Senior Test Architect with over 1.5 decades of experience in designing and managing complex, enterprise-scale quality transformations.",
        }


@router.get("/skills")
async def get_skills():
    """
    Get key skills organized by category.
    
    Returns:
        List of skill categories with items
    """
    # TODO: Extract from resume or use structured data
    return [
        {
            "category": "Leadership & Strategy",
            "items": [
                "Enterprise Quality Strategy",
                "Team Building & Scaling",
                "Executive Engagement",
                "Vendor Management",
                "Talent Development"
            ]
        },
        {
            "category": "Technical Expertise",
            "items": [
                "Microservices & Cloud-Native Testing",
                "Kubernetes (CKS/CKAD)",
                "Shift-Left & Contract Testing",
                "AI/ML in Testing",
                "Test Automation Architecture"
            ]
        },
        {
            "category": "Technology Stack",
            "items": [
                "Playwright, Cypress, Selenium, REST/gRPC",
                "Kubernetes, Docker, AWS, Azure",
                "Java, Python, TypeScript",
                "Jenkins, GitHub Actions, GitLab CI, ArgoCD"
            ]
        }
    ]


@router.get("/background")
async def get_background():
    """
    Get professional background and experience highlights.
    
    Returns:
        List of experience items
    """
    # TODO: Extract from resume experience section
    return [
        {
            "company": "Leading Financial Services",
            "role": "Senior Test Architect",
            "period": "Recent Years",
            "highlights": [
                "Standardized 'one way, same way' practices for 1,000+ testers",
                "Regular CIO/CTO advisor on quality strategy",
                "Built enterprise dashboards (Power BI) for quality risk visibility",
                "Implemented shift-left and contract testing strategies"
            ]
        },
        {
            "company": "Enterprise Organizations",
            "role": "QE Leader & Architect",
            "period": "15+ Years Experience",
            "highlights": [
                "Designed complex test automation frameworks",
                "Built QE organizations from ground up",
                "Architected quality transformations for tier-1 banking",
                "Led teams across multiple geographies"
            ]
        }
    ]


@router.get("/photo")
async def get_photo():
    """
    Get profile photo from resume.
    
    Returns:
        Image file or 404 if not found
    """
    # TODO: Extract photo from DOCX file
    # For now, return 404 - photo extraction will be implemented
    photo_path = Path(settings.chroma_db_path).parent.parent / "data" / "resume" / "photo.jpg"
    
    if photo_path.exists():
        return FileResponse(str(photo_path), media_type="image/jpeg")
    
    raise HTTPException(status_code=404, detail="Photo not found")

