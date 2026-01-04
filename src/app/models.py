from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List, Any
from datetime import datetime, date


class CareerPreferences(BaseModel):
    """Career preferences embedded in profile."""
    roles_targeted: Optional[List[str]] = None
    min_target_lpa: Optional[float] = None
    preferred_locations: Optional[List[str]] = None
    work_preference: Optional[List[str]] = None
    other_preferences: Optional[List[str]] = None


class EducationEntry(BaseModel):
    """
    Education entry structure - NEW FORMAT with degree type/name and grades.
    
    This structure supports the enhanced education form with:
    - Degree type (10th, 12th, diploma, bachelor, master, phd)
    - Degree name (specific degree like B.Tech, MBA, etc.)
    - Institution name
    - Grade type (percentage or cgpa)
    - Obtained marks/CGPA and total marks/max CGPA
    - Year of completion
    """
    degree_type: Optional[str] = None  # e.g., '10th', '12th', 'bachelor', 'master', 'phd', 'diploma'
    degree_name: Optional[str] = None  # e.g., 'B.Tech', 'MBA', 'SSLC', 'PUC Science'
    institution: Optional[str] = None  # College/University/School name
    grade_type: Optional[str] = None   # 'percentage' or 'cgpa'
    obtained_marks: Optional[str] = None  # Marks obtained (if grade_type is 'percentage')
    total_marks: Optional[str] = None     # Total marks (if grade_type is 'percentage')
    obtained_cgpa: Optional[str] = None   # CGPA obtained (if grade_type is 'cgpa')
    max_cgpa: Optional[str] = None        # Maximum CGPA scale (if grade_type is 'cgpa')
    year_of_completion: Optional[str] = None  # Year of completion e.g., '2024'
    percentage: Optional[str] = None      # Calculated percentage (for display purposes)
    
    # Legacy fields for backward compatibility
    degree: Optional[str] = None  # Old field - kept for backward compatibility
    field: Optional[str] = None   # Old field - kept for backward compatibility
    year: Optional[int] = None    # Old field - kept for backward compatibility


class ApiKeys(BaseModel):
    """API keys for various integrations."""
    gemini_ai_key: Optional[str] = None
    linkedin_api_key: Optional[str] = None
    naukri_api_key: Optional[str] = None
    indeed_api_key: Optional[str] = None
    gmail_api_key: Optional[str] = None


class OnboardingProfileUpdate(BaseModel):
    """
    Request model for updating onboarding profile.
    
    Education field accepts an array of EducationEntry objects with the new structure:
    [
        {
            "degree_type": "bachelor",
            "degree_name": "B.Tech",
            "institution": "Some University",
            "grade_type": "cgpa",
            "obtained_cgpa": "8.5",
            "max_cgpa": "10",
            "year_of_completion": "2024"
        },
        {
            "degree_type": "12th",
            "degree_name": "PUC Science",
            "institution": "Some College",
            "grade_type": "percentage",
            "obtained_marks": "450",
            "total_marks": "500",
            "year_of_completion": "2020"
        }
    ]
    """
    full_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    secondary_email: Optional[EmailStr] = None
    address: Optional[str] = None
    linkedin_url: Optional[str] = None
    github_username: Optional[str] = None
    skills: Optional[List[str]] = None
    career_preferences: Optional[Any] = None  # JSONB field - CareerPreferences structure
    education: Optional[Any] = None  # JSONB field - Array of EducationEntry objects
    api_keys: Optional[Any] = None  # JSONB field - ApiKeys structure
    onboarding_completed: Optional[bool] = False
    profile_photo_url: Optional[str] = None
    govt_id_url: Optional[str] = None


class OnboardingProfileResponse(BaseModel):
    """Response model for onboarding profile."""
    id: str
    full_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    secondary_email: Optional[str] = None
    address: Optional[str] = None
    linkedin_url: Optional[str] = None
    github_username: Optional[str] = None
    skills: Optional[List[str]] = None
    career_preferences: Optional[Any] = None  # JSONB - CareerPreferences
    education: Optional[Any] = None  # JSONB - Array of EducationEntry
    api_keys: Optional[Any] = None  # JSONB - ApiKeys
    onboarding_completed: bool
    profile_photo_url: Optional[str] = None
    govt_id_url: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
