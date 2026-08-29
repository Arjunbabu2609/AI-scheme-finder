import json
from pathlib import Path
from typing import List, Dict

class DataManager:
    """Manages scheme data and database operations"""
    
    def __init__(self):
        self.data_dir = Path(__file__).parent.parent / "data"
        self.data_dir.mkdir(exist_ok=True)
        
        self.schemes_file = self.data_dir / "schemes_db.json"
        self.categories_file = self.data_dir / "categories.json"
        
        self._initialize_data()
    
    def _initialize_data(self):
        """Initialize data files if they don't exist"""
        if not self.categories_file.exists():
            self._create_default_categories()
        
        if not self.schemes_file.exists():
            self._create_default_schemes()
    
    def _create_default_categories(self):
        """Create default categories"""
        categories = [
            {"id": 1, "name": "Agriculture", "icon": "🌾"},
            {"id": 2, "name": "Education", "icon": "🎓"},
            {"id": 3, "name": "Medical & Health", "icon": "⚕️"},
            {"id": 4, "name": "Business & Startups", "icon": "💼"},
            {"id": 5, "name": "Housing", "icon": "🏠"},
            {"id": 6, "name": "Transportation", "icon": "🚗"},
            {"id": 7, "name": "Old Age & Pensions", "icon": "👴"},
            {"id": 8, "name": "Social Welfare", "icon": "🤝"},
            {"id": 9, "name": "SC/ST/OBC Benefits", "icon": "📋"},
            {"id": 10, "name": "Women Empowerment", "icon": "👩"},
        ]
        
        with open(self.categories_file, 'w', encoding='utf-8') as f:
            json.dump(categories, f, indent=2, ensure_ascii=False)
    
    def _create_default_schemes(self):
        """Create default schemes - Sample data"""
        schemes = [
            {
                "id": 1,
                "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
                "category": "Agriculture",
                "department": "Ministry of Agriculture",
                "description": "Direct income support to all landholding farmers",
                "eligibility": {
                    "Age": "No specific age restriction",
                    "Land Ownership": "Agricultural land ownership required",
                    "Annual Income": "No income limit",
                    "Citizenship": "Indian citizens only"
                },
                "documents": [
                    "Aadhaar Card",
                    "Bank Account Details",
                    "Land Records/Ownership Certificate",
                    "Address Proof"
                ],
                "benefits": "₹6,000 per year in 3 installments",
                "registration_link": "https://pmkisan.gov.in/",
                "deadline": "Ongoing"
            },
            {
                "id": 2,
                "name": "Pradhan Mantri Awas Yojana",
                "category": "Housing",
                "department": "Ministry of Housing",
                "description": "Affordable housing for economically weaker sections",
                "eligibility": {
                    "Annual Income": "Up to ₹18 lakh",
                    "Household Size": "HUF or individual",
                    "Property Ownership": "Should not own pucca house",
                    "Age": "21 years and above"
                },
                "documents": [
                    "Aadhaar Card",
                    "Income Certificate",
                    "Voter ID/Driving License",
                    "Bank Account Details",
                    "Property Documents"
                ],
                "benefits": "Subsidy on home loan up to ₹2.67 lakh",
                "registration_link": "https://pmaymis.gov.in/",
                "deadline": "Ongoing"
            },
            {
                "id": 3,
                "name": "National Scholarship Portal",
                "category": "Education",
                "department": "Ministry of Education",
                "description": "Scholarships for meritorious and needy students",
                "eligibility": {
                    "Income Limit": "₹2.5 lakh (varies by scheme)",
                    "Merit": "Varies by scholarship",
                    "Class": "8 to Post-Graduation",
                    "Citizenship": "Indian citizens"
                },
                "documents": [
                    "Aadhaar Card",
                    "Income Certificate",
                    "Academic Certificates",
                    "Bank Account Details",
                    "Caste Certificate (if applicable)"
                ],
                "benefits": "₹500 to ₹25,000+ annually",
                "registration_link": "https://scholarships.gov.in/",
                "deadline": "As per individual schemes"
            },
            {
                "id": 4,
                "name": "Credit Guarantee Fund Scheme for Startups (CGTMSE)",
                "category": "Business & Startups",
                "department": "Ministry of Micro, Small & Medium Enterprises",
                "description": "Loan guarantee for startups without collateral",
                "eligibility": {
                    "Business Type": "Manufacturing or service sector",
                    "Loan Amount": "Up to ₹1 crore",
                    "Operating Period": "Started less than 5 years ago",
                    "Citizenship": "Indian citizen"
                },
                "documents": [
                    "Business Registration Certificate",
                    "GST Registration",
                    "Bank Account Details",
                    "Business Plan",
                    "Financial Projections",
                    "ID & Address Proof"
                ],
                "benefits": "100% credit guarantee coverage",
                "registration_link": "https://www.sidbi.in/",
                "deadline": "Ongoing"
            },
            {
                "id": 5,
                "name": "Ayushman Bharat - PMJAY",
                "category": "Medical & Health",
                "department": "Ministry of Labour & Employment",
                "description": "Health insurance for economically vulnerable families",
                "eligibility": {
                    "Annual Income": "Up to ₹5 lakh per family",
                    "Beneficiary": "Families as per SECC database",
                    "Coverage": "Secondary and tertiary healthcare"
                },
                "documents": [
                    "Ration Card/ID Proof",
                    "Address Proof",
                    "Registration details",
                    "Medical prescription (for claims)"
                ],
                "benefits": "₹5 lakh health insurance per family per year",
                "registration_link": "https://pmjay.gov.in/",
                "deadline": "Ongoing"
            },
            {
                "id": 6,
                "name": "Indira Gandhi National Old Age Pension Scheme",
                "category": "Old Age & Pensions",
                "department": "Ministry of Social Justice",
                "description": "Monthly pension for senior citizens",
                "eligibility": {
                    "Age": "60 years and above",
                    "Income Limit": "Below poverty line",
                    "Citizenship": "Indian citizen",
                    "Residency": "Permanent resident"
                },
                "documents": [
                    "Age Proof (Birth Certificate/Voter ID)",
                    "Income Certificate",
                    "Address Proof",
                    "Bank Account Details",
                    "Photograph"
                ],
                "benefits": "₹500-1000 per month (varies by state)",
                "registration_link": "https://ssup.gov.in/",
                "deadline": "Ongoing"
            }
        ]
        
        with open(self.schemes_file, 'w', encoding='utf-8') as f:
            json.dump(schemes, f, indent=2, ensure_ascii=False)
    
    def get_categories(self) -> List[Dict]:
        """Get all categories"""
        try:
            with open(self.categories_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading categories: {e}")
            return []
    
    def get_schemes_by_category(self, category: str) -> List[Dict]:
        """Get schemes filtered by category"""
        try:
            with open(self.schemes_file, 'r', encoding='utf-8') as f:
                all_schemes = json.load(f)
            
            return [s for s in all_schemes if s.get('category') == category]
        except Exception as e:
            print(f"Error loading schemes: {e}")
            return []
    
    def search_schemes(self, query: str) -> List[Dict]:
        """Search schemes by name or description"""
        try:
            with open(self.schemes_file, 'r', encoding='utf-8') as f:
                all_schemes = json.load(f)
            
            query_lower = query.lower()
            results = []
            
            for scheme in all_schemes:
                if (query_lower in scheme.get('name', '').lower() or
                    query_lower in scheme.get('description', '').lower()):
                    results.append(scheme)
            
            return results
        except Exception as e:
            print(f"Error searching schemes: {e}")
            return []
    
    def search_by_keyword(self, keyword: str) -> List[Dict]:
        """Search schemes by keyword across all fields"""
        try:
            with open(self.schemes_file, 'r', encoding='utf-8') as f:
                all_schemes = json.load(f)
            
            keyword_lower = keyword.lower()
            results = []
            
            for scheme in all_schemes:
                scheme_str = json.dumps(scheme).lower()
                if keyword_lower in scheme_str:
                    results.append(scheme)
            
            return results
        except Exception as e:
            print(f"Error searching by keyword: {e}")
            return []
    
    def filter_schemes_by_eligibility(self, age: int = None, income: int = None) -> List[Dict]:
        """Filter schemes based on basic eligibility"""
        try:
            with open(self.schemes_file, 'r', encoding='utf-8') as f:
                all_schemes = json.load(f)
            
            results = []
            
            for scheme in all_schemes:
                eligible = True
                eligibility = scheme.get('eligibility', {})
                
                # Simple income check
                if income and 'Income Limit' in eligibility:
                    try:
                        limit = int(eligibility['Income Limit'].replace('₹', '').replace(',', '').split()[0])
                        if income > limit:
                            eligible = False
                    except:
                        pass
                
                if eligible:
                    results.append(scheme)
            
            return results
        except Exception as e:
            print(f"Error filtering schemes: {e}")
            return []
    
    def get_all_schemes(self) -> List[Dict]:
        """Get all schemes"""
        try:
            with open(self.schemes_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading all schemes: {e}")
            return []
    
    def add_scheme(self, scheme: Dict) -> bool:
        """Add a new scheme to database"""
        try:
            schemes = self.get_all_schemes()
            scheme['id'] = max([s.get('id', 0) for s in schemes], default=0) + 1
            schemes.append(scheme)
            
            with open(self.schemes_file, 'w', encoding='utf-8') as f:
                json.dump(schemes, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error adding scheme: {e}")
            return False
    
    def update_scheme(self, scheme_id: int, updates: Dict) -> bool:
        """Update existing scheme"""
        try:
            schemes = self.get_all_schemes()
            
            for scheme in schemes:
                if scheme.get('id') == scheme_id:
                    scheme.update(updates)
                    
                    with open(self.schemes_file, 'w', encoding='utf-8') as f:
                        json.dump(schemes, f, indent=2, ensure_ascii=False)
                    
                    return True
            
            return False
        except Exception as e:
            print(f"Error updating scheme: {e}")
            return False