import re
from typing import Dict, Tuple

def validate_eligibility(user_data: Dict, scheme_requirements: Dict) -> Tuple[bool, Dict]:
    """
    Validate if user meets scheme requirements
    
    Returns:
        Tuple[bool, Dict]: (is_eligible, detailed_results)
    """
    results = {
        "eligible": True,
        "matched_criteria": [],
        "failed_criteria": [],
        "warnings": []
    }
    
    # Age validation
    if "age" in user_data and "age_min" in scheme_requirements:
        if user_data["age"] < scheme_requirements["age_min"]:
            results["failed_criteria"].append(
                f"Age: Must be at least {scheme_requirements['age_min']} years"
            )
            results["eligible"] = False
        else:
            results["matched_criteria"].append("Age requirement met")
    
    # Income validation
    if "income" in user_data and "income_limit" in scheme_requirements:
        if user_data["income"] > scheme_requirements["income_limit"]:
            results["failed_criteria"].append(
                f"Income: Must be below ₹{scheme_requirements['income_limit']:,}"
            )
            results["eligible"] = False
        else:
            results["matched_criteria"].append("Income requirement met")
    
    # Education validation
    if "education" in user_data and "education_required" in scheme_requirements:
        required = scheme_requirements["education_required"]
        if not is_education_sufficient(user_data["education"], required):
            results["failed_criteria"].append(
                f"Education: Must have {required} qualification"
            )
            results["eligible"] = False
        else:
            results["matched_criteria"].append("Education requirement met")
    
    # Caste validation (if applicable)
    if "caste" in scheme_requirements:
        if "caste" not in user_data:
            results["warnings"].append("Caste information required for this scheme")
        elif user_data["caste"] not in scheme_requirements["caste"]:
            results["failed_criteria"].append(
                f"Not eligible based on caste criteria"
            )
            results["eligible"] = False
        else:
            results["matched_criteria"].append("Caste eligibility confirmed")
    
    # Employment status validation
    if "employment_status" in scheme_requirements:
        required_status = scheme_requirements["employment_status"]
        if user_data.get("employment_status") not in required_status:
            results["failed_criteria"].append(
                f"Employment status: Must be {'/'.join(required_status)}"
            )
            results["eligible"] = False
    
    return results["eligible"], results

def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone: str) -> bool:
    """Validate Indian phone number"""
    pattern = r'^[6-9]\d{9}$'
    phone_digits = re.sub(r'\D', '', phone)
    return re.match(pattern, phone_digits) is not None

def validate_aadhar(aadhar: str) -> bool:
    """Validate Aadhar number format"""
    aadhar_digits = re.sub(r'\D', '', aadhar)
    return len(aadhar_digits) == 12 and aadhar_digits.isdigit()

def validate_pan(pan: str) -> bool:
    """Validate PAN format"""
    pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]{1}$'
    return re.match(pattern, pan.upper()) is not None

def validate_documents(required_docs: list, provided_docs: list) -> Dict:
    """Check if all required documents are provided"""
    results = {
        "all_provided": True,
        "provided": [],
        "missing": [],
        "extra": []
    }
    
    for doc in required_docs:
        if doc in provided_docs:
            results["provided"].append(doc)
        else:
            results["missing"].append(doc)
            results["all_provided"] = False
    
    for doc in provided_docs:
        if doc not in required_docs:
            results["extra"].append(doc)
    
    return results

def is_education_sufficient(user_education: str, required_education: str) -> bool:
    """Check if user has sufficient education level"""
    education_hierarchy = {
        "primary": 1,
        "secondary": 2,
        "higher_secondary": 3,
        "diploma": 3.5,
        "graduation": 4,
        "post_graduation": 5,
        "phd": 6
    }
    
    user_level = education_hierarchy.get(user_education.lower(), 0)
    required_level = education_hierarchy.get(required_education.lower(), 0)
    
    return user_level >= required_level

def validate_income_certificate(annual_income: float, certificate_limit: float) -> bool:
    """Validate if income is within certificate limits"""
    return annual_income <= certificate_limit

def validate_land_ownership(land_area: float, scheme_min: float = None) -> bool:
    """Validate land ownership eligibility"""
    if scheme_min:
        return land_area >= scheme_min
    return land_area > 0

def validate_family_size(family_size: int, max_allowed: int = None) -> bool:
    """Validate family size eligibility"""
    if max_allowed:
        return family_size <= max_allowed
    return family_size > 0

def get_eligibility_score(user_data: Dict, scheme: Dict) -> float:
    """
    Calculate eligibility score (0-100)
    Higher score = better eligibility match
    """
    score = 0
    max_score = 100
    criteria_weight = max_score / max(1, len(scheme.get("eligibility", {})))
    
    for criterion, requirement in scheme.get("eligibility", {}).items():
        if criterion.lower() in user_data:
            # Simple scoring - can be enhanced
            if isinstance(requirement, dict):
                if "min" in requirement and user_data[criterion.lower()] >= requirement["min"]:
                    score += criteria_weight
                elif "max" in requirement and user_data[criterion.lower()] <= requirement["max"]:
                    score += criteria_weight
            else:
                if str(user_data[criterion.lower()]).lower() == str(requirement).lower():
                    score += criteria_weight
    
    return min(score, 100)

def generate_eligibility_report(user_data: Dict, scheme: Dict) -> str:
    """Generate a human-readable eligibility report"""
    eligible, details = validate_eligibility(user_data, scheme)
    
    report = f"\n📋 ELIGIBILITY REPORT FOR {scheme.get('name', 'Scheme')}\n"
    report += "=" * 60 + "\n"
    
    if eligible:
        report += "✅ YOU ARE ELIGIBLE FOR THIS SCHEME\n\n"
    else:
        report += "❌ YOU DO NOT MEET THE ELIGIBILITY CRITERIA\n\n"
    
    if details["matched_criteria"]:
        report += "✓ Matched Criteria:\n"
        for item in details["matched_criteria"]:
            report += f"  • {item}\n"
    
    if details["failed_criteria"]:
        report += "\n✗ Failed Criteria:\n"
        for item in details["failed_criteria"]:
            report += f"  • {item}\n"
    
    if details["warnings"]:
        report += "\n⚠️ Warnings:\n"
        for item in details["warnings"]:
            report += f"  • {item}\n"
    
    return report