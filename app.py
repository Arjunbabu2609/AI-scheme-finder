import streamlit as st
import json
from pathlib import Path
from utils.groq_handler import GroqHandler
from utils.data_manager import DataManager
from utils.validators import validate_eligibility

# Page configuration
st.set_page_config(
    page_title="Government Schemes & Scholarships Portal",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS
st.markdown("""
<style>

/* ---------------- Main Settings ---------------- */

html, body, [class*="css"]{
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.main {
    padding-top: 1.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* ---------------- Header/Hero Section ---------------- */

.hero {
    background: linear-gradient(135deg, #0F4C81 0%, #1F6AA5 50%, #2A7FC7 100%);
    color: white;
    padding: 45px;
    border-radius: 20px;
    margin-bottom: 30px;
    box-shadow: 0px 8px 25px rgba(15, 76, 129, 0.25);
}

.hero h1 {
    margin-bottom: 12px;
    font-size: 2.5em;
    font-weight: 700;
}

.hero p {
    font-size: 18px;
    opacity: 0.95;
    line-height: 1.6;
}

/* ---------------- Scheme Cards (Browse Page) ---------------- */

.scheme-card {
    background: white;
    border-radius: 15px;
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 0 4px 15px rgba(15, 76, 129, 0.12);
    border-left: 5px solid #1F6AA5;
    transition: all 0.3s ease;
    border-top: 3px solid #2A7FC7;
}

.scheme-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 30px rgba(15, 76, 129, 0.2);
    border-left-color: #0F4C81;
}

.scheme-card h3 {
    color: #0F4C81;
    margin-bottom: 15px;
    font-size: 1.3em;
    font-weight: 600;
}

/* ---------------- Information Boxes ---------------- */

.eligibility {
    background: linear-gradient(135deg, #E3F2FD 0%, #BBDEFB 100%);
    border-left: 5px solid #1F6AA5;
    border-radius: 10px;
    padding: 18px;
    margin: 15px 0;
}

.documents {
    background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
    border-left: 5px solid #388E3C;
    border-radius: 10px;
    padding: 18px;
    margin: 15px 0;
}

.benefits {
    background: linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%);
    border-left: 5px solid #F57C00;
    border-radius: 10px;
    padding: 18px;
    margin: 15px 0;
}

/* ---------------- Metrics Cards (Home Page) ---------------- */

.metric-card {
    background: white;
    text-align: center;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(15, 76, 129, 0.1);
    transition: all 0.3s ease;
    border-top: 4px solid #1F6AA5;
}

.metric-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 8px 25px rgba(15, 76, 129, 0.2);
}

.metric-number {
    font-size: 42px;
    font-weight: 800;
    color: #0F4C81;
    margin-bottom: 8px;
}

.metric-title {
    color: #555;
    font-size: 15px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* ---------------- Sidebar Styling ---------------- */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0F4C81 0%, #1F6AA5 100%);
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* ---------------- Buttons ---------------- */

.stButton > button {
    width: 100%;
    border-radius: 10px;
    background: linear-gradient(90deg, #0F4C81, #1F6AA5);
    color: white;
    border: none;
    height: 45px;
    font-weight: 600;
    transition: all 0.3s ease;
    box-shadow: 0 4px 10px rgba(15, 76, 129, 0.2);
}

.stButton > button:hover {
    background: linear-gradient(90deg, #0C3A63, #1A5A8F);
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(15, 76, 129, 0.3);
}

/* ---------------- Select Box & Inputs ---------------- */

.stSelectbox div, .stTextInput input, .stNumberInput input {
    border-radius: 10px !important;
    border: 1.5px solid #E0E0E0 !important;
}

.stSelectbox div:focus-within {
    border-color: #1F6AA5 !important;
    box-shadow: 0 0 5px rgba(31, 106, 165, 0.2) !important;
}

/* ---------------- Expander Box Styling ---------------- */

.streamlit-expanderHeader {
    background-color: #F5F5F5 !important;
    border-radius: 10px !important;
    border: 1px solid #E0E0E0 !important;
}

/* ---------------- Section Headers ---------------- */

section h2 {
    color: #0F4C81;
    border-bottom: 3px solid #1F6AA5;
    padding-bottom: 12px;
    margin-bottom: 25px;
    font-weight: 700;
}

section h3 {
    color: #1F6AA5;
    margin-top: 20px;
    margin-bottom: 15px;
}

/* ---------------- Categories Dropdown Container ---------------- */

.categories-container {
    background: linear-gradient(135deg, #E3F2FD 0%, #F3E5F5 100%);
    border-radius: 15px;
    padding: 25px;
    margin: 25px 0;
    border: 2px solid #1F6AA5;
}

/* ---------------- Footer Redesign ---------------- */

.footer {
    background: linear-gradient(135deg, #0F4C81 0%, #1F6AA5 100%);
    color: white;
    margin-top: 50px;
    padding: 20px 30px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 8px 25px rgba(15, 76, 129, 0.2);
}

.footer h4 {
    color: white;
    margin-bottom: 8px;
    font-size: 1.2em;
    font-weight: 700;
}

.footer p {
    font-size: 14px;
    opacity: 0.9;
    margin: 5px 0;
}

.footer-divider {
    height: 1.5px;
    background: rgba(255, 255, 255, 0.3);
    margin: 10px 0;
    border: none;
}

/* ---------------- About Section Cards ---------------- */

.about-card {
    background: white;
    border-radius: 15px;
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 0 4px 15px rgba(15, 76, 129, 0.1);
    border-left: 6px solid #1F6AA5;
}

.about-card h3 {
    color: #0F4C81;
    margin-bottom: 15px;
}

.stat-box {
    background: linear-gradient(135deg, #0F4C81 0%, #1F6AA5 100%);
    color: white;
    padding: 25px;
    border-radius: 12px;
    text-align: center;
    margin: 15px 0;
}

.stat-number {
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 8px;
}

.stat-label {
    font-size: 14px;
    opacity: 0.9;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* ---------------- Dividers ---------------- */

.stDivider {
    background-color: #1F6AA5 !important;
}

/* ---------------- Search Results Grid ---------------- */

.search-results-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 20px;
    margin-top: 20px;
}

@media (max-width: 768px) {
    .search-results-grid {
        grid-template-columns: 1fr;
    }
}

/* ---------------- Tab Styling ---------------- */

.streamlit-tabs {
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)

# ======================== TRANSLATION DICTIONARY ========================

TRANSLATIONS = {
    "en": {
        # Navigation
        "nav_title": "🏛️ Government Schemes Portal",
        "nav_home": "Home",
        "nav_browse": "Browse Schemes",
        "nav_search": "Search",
        "nav_about": "About",
        
        # Language Selector
        "select_language": "Select Language",
        "english": "English",
        "tamil": "Tamil",
        
        # Home Page
        "hero_title": "🏛️ Government Schemes & Scholarships Portal",
        "hero_desc": "Discover Central & State Government Schemes, Scholarships, Subsidies and Welfare Programs. Access 500+ schemes across 15+ categories designed to empower every citizen of India.",
        "categories_label": "Categories",
        "schemes_label": "Schemes",
        "benefits_label": "Benefits Available",
        "free_access_label": "Free Access",
        
        "about_section_title": "About This Portal",
        "about_points": [
            "✅ Discover government schemes matching your needs",
            "✅ Access scholarship opportunities across sectors",
            "✅ Find subsidy and welfare programs",
            "✅ Check eligibility criteria instantly",
            "✅ View required documentation",
            "✅ Direct registration and application links"
        ],
        "view_categories": "📚 View All Available Categories",
        "choose_categories": "Choose from",
        "categories_text": "categories to explore schemes:",
        "how_to_use": "How to Use",
        "how_to_steps": [
            "1. **Browse**: Explore schemes by categories",
            "2. **Search**: Find schemes using keywords or eligibility filters",
            "3. **Review**: Check eligibility and required documents",
            "4. **Apply**: Access direct links to official portals"
        ],
        
        # Browse Page
        "browse_title": "Browse Government Schemes",
        "browse_desc": "Explore comprehensive collection of government benefits",
        "select_category": "Select a Category:",
        "refresh": "🔄 Refresh",
        "found_schemes": "Found",
        "schemes_text": "schemes in this category",
        "scheme_label": "🏛️",
        "government_label": "Government",
        "state_label": "State",
        "category_label": "Category",
        "view_benefits": "💰 View Benefits",
        "benefits_text": "Benefits:",
        "show_details": "📖 Show Details",
        "hide_details": "📖 Hide Details",
        "apply_now": "👉 Apply Now",
        "eligibility_criteria": "✅ Eligibility Criteria:",
        "required_documents": "📄 Required Documents:",
        "no_documents": "No specific documents listed",
        
        # Search Page
        "search_title": "🔍 Search Schemes",
        "search_desc": "Find the perfect scheme using categories or keywords",
        "search_by": "Search by:",
        "search_category": "Category",
        "search_keyword": "Keyword",
        "search_eligibility": "Eligibility",
        "browse_category": "Browse by Category",
        "select_categories": "Select one or more categories:",
        "search_button": "🔍 Search",
        "found_text": "Found",
        "schemes_found": "schemes",
        "no_schemes_found": "No schemes found in selected categories.",
        "search_keyword_title": "Search by Keyword",
        "enter_keywords": "Enter keywords (e.g., 'education', 'farming', 'women'):",
        "matching_text": "schemes matching",
        "no_matching": "No schemes found matching",
        "try_keywords": "Try different keywords.",
        "filter_eligibility": "Filter by Eligibility",
        "age_input": "Age (optional):",
        "income_input": "Annual Income (₹):",
        "find_schemes": "🔍 Find Matching Schemes",
        "eligible_text": "Eligible",
        "enter_criteria": "Enter your age or income to find matching schemes.",
        
        # About Page
        "about_title": "About This Portal",
        "about_desc": "Your comprehensive guide to government benefits",
        "mission_title": "🎯 Our Mission",
        "mission_text": "Empower every Indian citizen with accessible, reliable information about government schemes, scholarships, subsidies, and welfare programs. We believe that every eligible individual should know about and benefit from government initiatives designed for their welfare.",
        "what_we_offer": "📚 What We Offer",
        "database_text": "✅ **Comprehensive Database**\n- 500+ verified government schemes\n- Updated regularly from official sources",
        "search_text": "✅ **Smart Search & Filters**\n- Search by category, keywords, or eligibility\n- Fast and intuitive search experience",
        "details_text": "✅ **Detailed Information**\n- Eligibility criteria\n- Required documentation\n- Direct application links",
        "categories_text": "✅ **Multiple Categories**\n- Education & Scholarships\n- Agriculture & Farming\n- Healthcare & Wellness\n- And 12+ more categories",
        "coverage_title": "🌍 Coverage & Scope",
        "coverage_text": "Our portal covers schemes from:",
        "coverage_left": "- 🏛️ Ministry of Finance (India)\n- 📚 Ministry of Education\n- 🌾 Ministry of Agriculture\n- 👨‍👩‍👧‍👦 Ministry of Social Justice",
        "coverage_right": "- 💼 Ministry of Labor & Employment\n- 👩 Ministry of Women & Child Development\n- 🏥 Ministry of Health\n- And 10+ other government departments",
        "available_categories": "📋 Available Categories (15+)",
        "key_features": "✨ Key Features",
        "features_left": "🔍 **Advanced Search** - Find schemes by name, category, or keywords\n\n📱 **Responsive Design** - Works on desktop, tablet, and mobile\n\n🔗 **Direct Links** - One-click access to official portals",
        "features_right": "✅ **Eligibility Checker** - Filter schemes by age and income\n\n📄 **Document Guide** - Know exactly what documents you need\n\n🔄 **Regular Updates** - Information updated from official sources",
        "data_sources": "📊 Data Sources",
        "data_sources_text": "All information is compiled from official government websites and verified regularly to ensure accuracy and currency. We maintain strict standards for data quality and ensure all schemes listed are currently active.",
        "disclaimer": "⚠️ Disclaimer:",
        "disclaimer_text": "This portal provides informational content sourced from official government platforms. Always verify information on the respective government websites before applying. We are not affiliated with any government agency.",
        "getting_started": "🚀 How to Get Started",
        "getting_started_steps": "**1. Browse:** Navigate to 'Browse Schemes' and select a category of interest\n**2. Search:** Use 'Search' page to find schemes using categories, keywords, or eligibility\n**3. Review:** Check eligibility criteria and required documents\n**4. Apply:** Click 'Apply Now' to go to the official government portal",
        
        # Footer
        "footer_title": "🏛️ Government Schemes & Scholarships Portal",
        "footer_desc": "Your trusted guide to discovering government benefits, scholarships, and subsidies for a better future.",
        "footer_tagline": "Empowering Indian citizens with access to 500+ schemes across 15+ categories",
        "footer_credit": "Built with ❤️ using Streamlit | © 2026 | All Rights Reserved",
        "footer_notice": "Not affiliated with any government agency | Information compiled from official sources",
    },
    
    "tamil": {
        # Navigation
        "nav_title": "🏛️ அரசு திட்டங்கள் போர்டல்",
        "nav_home": "முகப்பு",
        "nav_browse": "திட்டங்களை பார்க்க",
        "nav_search": "தேடல்",
        "nav_about": "இந்த இணையதளம் பற்றி",
        
        # Language Selector
        "select_language": "மொழியைத் தேர்ந்தெடுக்கவும்",
        "english": "ஆங்கிலம்",
        "tamil": "தமிழ்",
        
        # Home Page
        "hero_title": "🏛️ அரசு திட்டங்கள் மற்றும் உதவித்தொகை போர்டல்",
        "hero_desc": "மத்திய மற்றும் மாநில அரசு திட்டங்கள், உதவித்தொகைகள், மானியங்கள் மற்றும் நலத்திட்டங்களைக் கண்டறியவும். இந்தியாவின் ஒவ்வொரு குடிமகனையும் ஆற்றல்படுத்த வடிவமைக்கப்பட்ட 15+ பிரிவுகளில் 500+ திட்டங்களை அணுகவும்.",
        "categories_label": "பிரிவுகள்",
        "schemes_label": "திட்டங்கள்",
        "benefits_label": "கிடைக்கும் சலுகைகள்",
        "free_access_label": "இலவச அணுகல்",
        
        "about_section_title": "இந்த போர்டல் பற்றி",
        "about_points": [
            "✅ உங்கள் தேவைக்கு ஏற்ற அரசு திட்டங்களைக் கண்டறியவும்",
            "✅ முழு தொழிலகங்களில் உதவித்தொகை வாய்ப்புகளை அணுகவும்",
            "✅ மானிய மற்றும் நலத்திட்டங்களைக் கண்டறியவும்",
            "✅ விதிமுறைகளை உடனே சரிபார்க்கவும்",
            "✅ தேவையான ஆவணங்களைக் காணவும்",
            "✅ நরsinிக்க நேரடி இணைப்புகளை அணுகவும்"
        ],
        "view_categories": "📚 அனைத்து கிடைக்கும் பிரிவுகளைப் பார்க்கவும்",
        "choose_categories": "தேர்ந்தெடுக்கவும்",
        "categories_text": "திட்டங்களை ஆராய பிரிவுகள்:",
        "how_to_use": "எப்படி பயன்படுத்துவது",
        "how_to_steps": [
            "1. **பிரிவுகளைப் பார்க்கவும்**: பிரிவுகளின் மூலம் திட்டங்களை ஆராயவும்",
            "2. **தேடுங்கள்**: முக்கிய சொற்கள் அல்லது விதிமுறை வடிப்பிகளைப் பயன்படுத்தி திட்டங்களைக் கண்டறியவும்",
            "3. **ஆய்வு செய்யவும்**: விதிமுறைகள் மற்றும் தேவையான ஆவணங்களைச் சரிபார்க்கவும்",
            "4. **விண்ணப்பிக்கவும்**: அரசாங்க போர்டலுக்கு நேரடி இணைப்புகளை அணுகவும்"
        ],
        
        # Browse Page
        "browse_title": "அரசு திட்டங்களைப் பார்க்கவும்",
        "browse_desc": "அரசு சலுகைகளின் விரிவான தொகுப்பை ஆராயவும்",
        "select_category": "பிரிவைத் தேர்ந்தெடுக்கவும்:",
        "refresh": "🔄 புதுப்பிக்கவும்",
        "found_schemes": "கண்டறியப்பட்ட",
        "schemes_text": "இந்த பிரிவில் திட்டங்கள்",
        "scheme_label": "🏛️",
        "government_label": "அரசாங்கம்",
        "state_label": "மாநிலம்",
        "category_label": "பிரிவு",
        "view_benefits": "💰 சலுகைகளைப் பார்க்கவும்",
        "benefits_text": "சலுகைகள்:",
        "show_details": "📖 விவரங்களைக் காட்டவும்",
        "hide_details": "📖 விவரங்களை மறைக்கவும்",
        "apply_now": "👉 இப்போது விண்ணப்பிக்கவும்",
        "eligibility_criteria": "✅ விதிமுறை அளவுகோல்:",
        "required_documents": "📄 தேவையான ஆவணங்கள்:",
        "no_documents": "குறிப்பிடப்பட்ட குறிப்பிட்ட ஆவணங்கள் இல்லை",
        
        # Search Page
        "search_title": "🔍 திட்டங்களைத் தேடுங்கள்",
        "search_desc": "பிரிவுகள் அல்லது முக்கிய சொற்களைப் பயன்படுத்தி சரியான திட்டத்தைக் கண்டறியவும்",
        "search_by": "இதன் மூலம் தேடுங்கள்:",
        "search_category": "பிரிவு",
        "search_keyword": "முக்கிய சொல்",
        "search_eligibility": "விதிமுறைகள்",
        "browse_category": "பிரிவின் மூலம் பார்க்கவும்",
        "select_categories": "ஒன்று அல்லது அதற்கு மேற்பட்ட பிரிவுகளைத் தேர்ந்தெடுக்கவும்:",
        "search_button": "🔍 தேடுங்கள்",
        "found_text": "கண்டறியப்பட்ட",
        "schemes_found": "திட்டங்கள்",
        "no_schemes_found": "தேர்ந்தெடுக்கப்பட்ட பிரிவுகளில் திட்டங்கள் கண்டறியப்படவில்லை.",
        "search_keyword_title": "முக்கிய சொல்லின் மூலம் தேடுங்கள்",
        "enter_keywords": "முக்கிய சொற்களை உள்ளிடவும் (எ.கா., 'கல்வி', 'விவசாயம்', 'பெண்கள்'):",
        "matching_text": "திட்டங்கள் பொருந்துகின்றன",
        "no_matching": "பொருந்தாத திட்டங்கள் கண்டறியப்படவில்லை",
        "try_keywords": "வெவ்வேறு முக்கிய சொற்களை முயற்சிக்கவும்.",
        "filter_eligibility": "விதிமுறைகளின் மூலம் வடிப்பிக்கவும்",
        "age_input": "வயது (விருப்பமாக):",
        "income_input": "வருடாந்த வருமானம் (₹):",
        "find_schemes": "🔍 பொருந்தி திட்டங்களைக் கண்டறியவும்",
        "eligible_text": "விதிகளுக்கு உட்பட்ட",
        "enter_criteria": "பொருந்தி திட்டங்களைக் கண்டறிய உங்கள் வயது அல்லது வருமானத்தை உள்ளிடவும்.",
        
        # About Page
        "about_title": "இந்த போர்டல் பற்றி",
        "about_desc": "அரசு சலுகைகளைப் பற்றிய உங்கள் விரிவான வழிகாட்டி.",
        "mission_title": "🎯 நமது நோக்கம்",
        "mission_text": "ஒவ்வொரு இந்திய குடிமகனையும் அரசு திட்டங்கள், உதவித்தொகைகள், மானியங்கள் மற்றும் நலத்திட்டங்களைப் பற்றிய அணுகக்கூடிய, நம்பகமான தகவலுடன் ஆற்றல்படுத்தவும். ஒவ்வொரு விதிகளுக்கு உட்பட்ட நபரும் தங்கள் நலனுக்காக வடிவமைக்கப்பட்ட அரசு முன்னேற்றங்களைப் பற்றி அறிந்து பயன்பெற வேண்டும் என்று நாங்கள் நம்புகிறோம்.",
        "what_we_offer": "📚 நாங்கள் வழங்குவது",
        "database_text": "✅ **விரிவான தரவுசேகரணம்**\n- 500+ சரிபார்க்கப்பட்ட அரசு திட்டங்கள்\n- அரசாங்க மூலங்களிலிருந்து தவறாமல் புதுப்பிக்கப்பட்ட",
        "search_text": "✅ **புத்திசாலி தேடல் மற்றும் வடிப்பிகள்**\n- பிரிவு, முக்கிய சொற்கள் அல்லது விதிமுறைகளின் மூலம் தேடுங்கள்\n- வேகமான மற்றும் உள்ளுணர்வூட்ட தேடல் அভிজ்ஞதை",
        "details_text": "✅ **விস்தারமான தகவல்**\n- விதிமுறை அளவுகோல்\n- தேவையான ஆவணங்கள்\n- நேரடி விண்ணப்பம் செய்ய இணைப்புகள்",
        "categories_text": "✅ **பல பிரிவுகள்**\n- கல்வி மற்றும் உதவித்தொகைகள்\n- விவசாயம் மற்றும் பண்ணை வேலை\n- சுகாதாரம் மற்றும் ஆரோக்கியம்\n- மற்றும் 12+ கூடுதல் பிரிவுகள்",
        "coverage_title": "🌍 பாதுகாப்பு மற்றும் பரப்பளவு",
        "coverage_text": "நமது போர்டல் கீழ்கண்ட திட்டங்களைக் குறிப்பிடுகிறது:",
        "coverage_left": "- 🏛️ நிதி அமைச்சு (இந்தியா)\n- 📚 கல்வி அமைச்சு\n- 🌾 விவசாயம் அமைச்சு\n- 👨‍👩‍👧‍👦 சामூக நீதி அமைச்சு",
        "coverage_right": "- 💼 உழைப்பு மற்றும் பணிமுறை அமைச்சு\n- 👩 பெண்கள் மற்றும் குழந்தை வளர்ச்சி அமைச்சு\n- 🏥 சுகாதாரம் அமைச்சு\n- மற்றும் 10+ கூடுதல் அரசு திணைக்களங்கள்",
        "available_categories": "📋 கிடைக்கும் பிரிவுகள் (15+)",
        "key_features": "✨ முக்கிய அம்சங்கள்",
        "features_left": "🔍 **மேம்பட்ட தேடல்** - பெயர், பிரிவு அல்லது முக்கிய சொற்களின் மூலம் திட்டங்களைக் கண்டறியவும்\n\n📱 **வினையுள்ள வடிவமைப்பு** - மேজை, தட்டு மற்றும் கைப்பேசியில் வேலை செய்கிறது\n\n🔗 **நேரடி இணைப்புகள்** - அரசாங்க போர்டலுக்கு ஒரே கிளிக் அணுகல்",
        "features_right": "✅ **விதிமுறை சோதனை** - வயது மற்றும் வருமானத்தின் மூலம் வடிப்பிக்கப்பட்ட திட்டங்கள்\n\n📄 **ஆவண வழிகாட்டி** - உங்களுக்கு தேவையான ஆவணங்களை சரியாக அறிந்தெடுக்கவும்\n\n🔄 **தவறாமல் புதுப்பிக்கவும்** - அரசாங்க மூலங்களிலிருந்து புதுப்பிக்கப்பட்ட தகவல்",
        "data_sources": "📊 தரவு மூலங்கள்",
        "data_sources_text": "அனைத்து தகவலும் அரசாங்க வலைதளங்களிலிருந்து தொகுக்கப்பட்டு, கூட்டாரமையை உறுதிசெய்ய தவறாமல் சரிபார்க்கப்படுகிறது. தகவல் தரத்தை உயர்த்த நாங்கள் கடுமையான தரவரிசைகளை பராமரிக்கிறோம் மற்றும் பட்டியலிடப்பட்ட அனைத்து திட்டங்களும் தற்போது செயல்பாட்டில் உள்ளன என்று உறுதி செய்கிறோம்.",
        "disclaimer": "⚠️ எச்சரிக்கை:",
        "disclaimer_text": "இந்த போர்டல் அரசாங்க வலைதளங்களிலிருந்து தொகுக்கப்பட்ட தகவல் உள்ளடக்கத்தை வழங்குகிறது. விண்ணப்பிக்கும் முன் தொடர்புடைய அரசாங்க வலைதளங்களில் தகவலை எப்போதும் சரிபார்க்கவும். நாங்கள் எந்த அரசாங்க நிறுவனத்திற்கும் தொடர்பற்றவர்கள்.",
        "getting_started": "🚀 எப்படி தொடங்குவது",
        "getting_started_steps": "**1. பிரிவுகளைப் பார்க்கவும்:** 'திட்டங்களைப் பார்க்க' சென்று ஆர்வப்பட்ட பிரிவைத் தேர்ந்தெடுக்கவும்\n**2. தேடுங்கள்:** 'தேடல்' பக்கத்தைப் பயன்படுத்தி பிரிவுகள், முக்கிய சொற்கள் அல்லது விதிமுறைகளைப் பயன்படுத்தி திட்டங்களைக் கண்டறியவும்\n**3. ஆய்வு செய்யவும்:** விதிமுறைகள் மற்றும் தேவையான ஆவணங்களைச் சரிபார்க்கவும்\n**4. விண்ணப்பிக்கவும்:** அரசாங்க போர்டலுக்கு 'இப்போது விண்ணப்பிக்கவும்' என்பதைக் கிளிக் செய்யவும்",
        
        # Footer
        "footer_title": "🏛️ அரசு திட்டங்கள் மற்றும் உதவித்தொகை போர்டல்",
        "footer_desc": "அரசு சலுகைகள், உதவித்தொகைகள் மற்றும் மானியங்களைக் கண்டறிவதற்கான உங்கள் நம்பகமான வழிகாட்டி ஒரு சிறந்த எதிர்காலத்திற்காக.",
        "footer_tagline": "15+ பிரிவுகளில் 500+ திட்டங்களுக்கான அணுகல் மூலம் இந்திய குடிமகனை ஆற்றல்படுத்துதல்",
        "footer_credit": "❤️ உடன் கட்டப்பட்ட Streamlit இல் | © 2026 | அனைத்து உரிமைகளும் সংரக்ষித்து வைக்கப்பட்டுள்ளன",
        "footer_notice": "எந்த அரசாங்க நிறுவனத்திற்கும் தொடர்பற்றவர் | அரசாங்க மூலங்களிலிருந்து தொகுக்கப்பட்ட தகவல்",
    }
}

# ======================== INITIALIZE LANGUAGE SETTING ========================

def show_language_selector():
    """Show language selection on first load"""
    if 'language' not in st.session_state:
        st.session_state.language = None
    
    if st.session_state.language is None:
        # Create a centered modal-like display
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div style="text-align: center; padding: 40px; background: linear-gradient(135deg, #0F4C81 0%, #1F6AA5 100%); 
                        border-radius: 20px; color: white;">
            <h2 style="margin-bottom: 30px; color: white;">🌐 Choose Language</h2>
            <p style="font-size: 18px; margin-bottom: 40px;">Select your preferred language</p>
            </div>
            """, unsafe_allow_html=True)
            
            lang_col1, lang_col2 = st.columns(2)
            
            with lang_col1:
                if st.button("🇬🇧 English", use_container_width=True, key="lang_en"):
                    st.session_state.language = "en"
                    st.rerun()
            
            with lang_col2:
                if st.button("🇮🇳 Tamil (தமிழ்)", use_container_width=True, key="lang_ta"):
                    st.session_state.language = "tamil"
                    st.rerun()
        
        st.stop()

# ======================== HELPER FUNCTION ========================

def t(key):
    """Get translated text for a key"""
    lang = st.session_state.get('language', 'en')
    text_dict = TRANSLATIONS.get(lang, TRANSLATIONS['en'])
    return text_dict.get(key, key)

# ======================== MAIN APP ========================

# Show language selector if not selected
show_language_selector()

# Initialize session state
if 'data_manager' not in st.session_state:
    st.session_state.data_manager = DataManager()

if 'groq_handler' not in st.session_state:
    st.session_state.groq_handler = GroqHandler()

if 'expanded_schemes' not in st.session_state:
    st.session_state.expanded_schemes = {}

# Sidebar configuration
st.sidebar.title(t("nav_title"))

# Language selector in sidebar
st.sidebar.divider()
current_lang = st.session_state.get('language', 'en')
lang_display = t("english") if current_lang == "en" else t("tamil")
st.sidebar.info(f"🌐 {t('select_language')}: **{lang_display}**")

if st.sidebar.button("🔄 " + ("Change Language" if current_lang == "en" else "மொழியை மாற்றுங்கள்")):
    st.session_state.language = None
    st.rerun()

st.sidebar.divider()

page = st.sidebar.radio(t("select_language"), [t("nav_home"), t("nav_browse"), t("nav_search"), t("nav_about")], key="nav_radio")

# Load categories
data_manager = st.session_state.data_manager
categories = data_manager.get_categories()


def render_home():
    st.markdown(f"""
    <div class="hero">
    <h1>{t("hero_title")}</h1>
    <p>{t("hero_desc")}</p>
    </div>
    """, unsafe_allow_html=True)

    # Dashboard Statistics
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-number">{len(categories)}+</div>
        <div class="metric-title">{t("categories_label")}</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-number">500+</div>
        <div class="metric-title">{t("schemes_label")}</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-number">₹ Lakhs</div>
        <div class="metric-title">{t("benefits_label")}</div>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown(f"""
        <div class="metric-card">
        <div class="metric-number">100%</div>
        <div class="metric-title">{t("free_access_label")}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # About Section
    st.markdown(f"### {t('about_section_title')}\n")
    for point in t("about_points"):
        st.markdown(point)

    st.divider()

    # Categories Dropdown
    with st.expander(t("view_categories"), expanded=False):
        st.markdown(f"""
        <div class="categories-container">
        <p style="font-size: 16px; color: #0F4C81; font-weight: 600; margin-bottom: 20px;">
        {t("choose_categories")} <strong>{len(categories)}+</strong> {t("categories_text")}
        </p>
        """, unsafe_allow_html=True)

        cols = st.columns(3)
        for idx, cat in enumerate(categories):
            with cols[idx % 3]:
                st.markdown(f"""
                <div style="background: white; padding: 12px; border-radius: 8px; 
                            border-left: 4px solid #1F6AA5; margin-bottom: 10px;">
                <strong style="color: #0F4C81;">{idx + 1}. {cat['name']}</strong>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    st.markdown(f"### {t('how_to_use')}\n")
    for step in t("how_to_steps"):
        st.markdown(step)


def render_browse_schemes():
    st.markdown(f"""
    <div class="hero">
    <h2 style="color: white; border: none; margin: 0;">{t("browse_title")}</h2>
    <p style="color: white; margin-top: 10px;">{t("browse_desc")}</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])

    with col1:
        selected_category = st.selectbox(
            t("select_category"),
            [cat['name'] for cat in categories],
            key="category_select"
        )

    with col2:
        if st.button(t("refresh"), use_container_width=True):
            st.rerun()

    st.divider()

    category_data = next(
        (cat for cat in categories if cat['name'] == selected_category),
        None
    )

    if category_data:
        schemes = data_manager.get_schemes_by_category(selected_category)

        st.subheader(f"📋 {selected_category}")
        st.markdown(f"<p style='color: #666; font-size: 15px;'>{t('found_schemes')} <strong>{len(schemes)}</strong> {t('schemes_text')}</p>", 
                   unsafe_allow_html=True)

        if schemes:
            cols = st.columns(2)

            for idx, scheme in enumerate(schemes):
                with cols[idx % 2]:
                    scheme_id = scheme.get('id', idx)
                    is_expanded = st.session_state.expanded_schemes.get(scheme_id, False)

                    st.markdown(f"""
                    <div class="scheme-card">
                    <h3>{t("scheme_label")} {scheme.get('scheme_name', 'Unknown Scheme')}</h3>
                    <table style="width:100%; font-size:14px; border-collapse:collapse;">
                    <tr>
                        <td width="35%"><b>{t("government_label")}</b></td>
                        <td>{scheme.get('government', 'N/A')}</td>
                    </tr>
                    <tr>
                        <td><b>{t("state_label")}</b></td>
                        <td>{scheme.get('state', 'N/A')}</td>
                    </tr>
                    <tr>
                        <td><b>{t("category_label")}</b></td>
                        <td>{scheme.get('category', 'N/A')}</td>
                    </tr>
                    </table>
                    </div>
                    """, unsafe_allow_html=True)

                    with st.expander(t("view_benefits")):
                        st.markdown(f"""
                        <div class="benefits">
                        <strong>{t("benefits_text")}</strong><br>
                        {scheme.get('benefit', 'No benefit information available')}
                        </div>
                        """, unsafe_allow_html=True)

                    col_a, col_b = st.columns(2)
                    with col_a:
                        button_text = t("hide_details") if is_expanded else t("show_details")
                        if st.button(button_text, key=f"details_{scheme_id}", use_container_width=True):
                            st.session_state.expanded_schemes[scheme_id] = not is_expanded
                            st.rerun()

                    with col_b:
                        registration_link = scheme.get("application_link", "#")
                        st.markdown(f"[{t('apply_now')}]({registration_link})", help="Opens official government portal")

                    if is_expanded:
                        st.markdown(f"""
                        <div class="eligibility">
                        <strong>{t("eligibility_criteria")}</strong>
                        </div>
                        """, unsafe_allow_html=True)
                        st.write(scheme.get("eligibility", "Not Available"))

                        st.markdown(f"""
                        <div class="documents">
                        <strong>{t("required_documents")}</strong>
                        </div>
                        """, unsafe_allow_html=True)

                        documents = scheme.get('documents', [])
                        if documents:
                            for doc in documents:
                                st.write(f"• {doc}")
                        else:
                            st.write(t("no_documents"))

                        st.divider()


def render_search():
    st.markdown(f"""
    <div class="hero">
    <h2 style="color: white; border: none; margin: 0;">{t("search_title")}</h2>
    <p style="color: white; margin-top: 10px;">{t("search_desc")}</p>
    </div>
    """, unsafe_allow_html=True)

    search_type = st.radio(t("search_by"), [t("search_category"), t("search_keyword"), t("search_eligibility")], horizontal=True)

    st.divider()

    if search_type == t("search_category"):
        st.markdown(f"### {t('browse_category')}")

        selected_categories = st.multiselect(
            t("select_categories"),
            [cat['name'] for cat in categories],
            default=[categories[0]['name']] if categories else []
        )

        if selected_categories and st.button(t("search_button"), use_container_width=True):
            st.divider()
            results = []
            for cat in selected_categories:
                results.extend(data_manager.get_schemes_by_category(cat))

            if results:
                st.success(f"{t('found_text')} {len(results)} {t('schemes_found')}")

                cols = st.columns(2)
                for idx, scheme in enumerate(results):
                    with cols[idx % 2]:
                        scheme_id = scheme.get('id', idx)
                        is_expanded = st.session_state.expanded_schemes.get(scheme_id, False)

                        st.markdown(f"""
                        <div class="scheme-card">
                        <h3>{t("scheme_label")} {scheme.get('scheme_name', 'Unknown Scheme')}</h3>
                        <table style="width:100%; font-size:14px;">
                        <tr>
                            <td width="35%"><b>{t("category_label")}</b></td>
                            <td>{scheme.get('category', 'N/A')}</td>
                        </tr>
                        <tr>
                            <td><b>{t("state_label")}</b></td>
                            <td>{scheme.get('state', 'N/A')}</td>
                        </tr>
                        </table>
                        </div>
                        """, unsafe_allow_html=True)

                        with st.expander(t("view_benefits")):
                            st.write(scheme.get('benefit', 'No benefit information available'))

                        button_text = t("hide_details") if is_expanded else t("show_details")
                        if st.button(button_text, key=f"search_details_{scheme_id}", use_container_width=True):
                            st.session_state.expanded_schemes[scheme_id] = not is_expanded
                            st.rerun()

                        if is_expanded:
                            st.markdown(f"""<div class="eligibility"><strong>{t("eligibility_criteria")}</strong></div>""", unsafe_allow_html=True)
                            st.write(scheme.get("eligibility", "Not Available"))

                            st.markdown(f"""<div class="documents"><strong>{t("required_documents")}</strong></div>""", unsafe_allow_html=True)
                            for doc in scheme.get('documents', []):
                                st.write(f"• {doc}")
                            st.divider()
            else:
                st.info(t("no_schemes_found"))

    elif search_type == t("search_keyword"):
        st.markdown(f"### {t('search_keyword_title')}")
        keyword = st.text_input(t("enter_keywords"))

        if keyword and st.button(t("search_button"), use_container_width=True):
            st.divider()
            results = data_manager.search_by_keyword(keyword)

            if results:
                st.success(f"{t('found_text')} {len(results)} {t('schemes_found')} {t('matching_text')} '{keyword}'")

                cols = st.columns(2)
                for idx, scheme in enumerate(results):
                    with cols[idx % 2]:
                        scheme_id = scheme.get('id', idx)
                        is_expanded = st.session_state.expanded_schemes.get(scheme_id, False)

                        st.markdown(f"""
                        <div class="scheme-card">
                        <h3>{t("scheme_label")} {scheme.get('scheme_name', 'Unknown Scheme')}</h3>
                        <p style="color: #666; font-size: 13px; margin: 10px 0;">
                        <strong>{t("category_label")}:</strong> {scheme.get('category', 'N/A')}
                        </p>
                        </div>
                        """, unsafe_allow_html=True)

                        with st.expander(t("view_benefits")):
                            st.write(scheme.get('benefit', 'No benefit information available'))

                        button_text = t("hide_details") if is_expanded else t("show_details")
                        if st.button(button_text, key=f"keyword_details_{scheme_id}", use_container_width=True):
                            st.session_state.expanded_schemes[scheme_id] = not is_expanded
                            st.rerun()

                        if is_expanded:
                            st.markdown(f"""<div class="eligibility"><strong>{t("eligibility_criteria")}</strong></div>""", unsafe_allow_html=True)
                            st.write(scheme.get("eligibility", "Not Available"))

                            st.markdown(f"""<div class="documents"><strong>{t("required_documents")}</strong></div>""", unsafe_allow_html=True)
                            for doc in scheme.get('documents', []):
                                st.write(f"• {doc}")
                            st.divider()
            else:
                st.warning(f"{t('no_matching')} '{keyword}'. {t('try_keywords')}")

    elif search_type == t("search_eligibility"):
        st.markdown(f"### {t('filter_eligibility')}")

        col1, col2, col3 = st.columns(3)

        with col1:
            age = st.number_input(t("age_input"), min_value=0, max_value=120, value=0)
        with col2:
            income = st.number_input(t("income_input"), min_value=0, value=0)
        with col3:
            st.write("")

        if st.button(t("find_schemes"), use_container_width=True):
            st.divider()
            results = data_manager.filter_schemes_by_eligibility(age, income) if age > 0 or income > 0 else []

            if results:
                st.success(f"{t('found_text')} {len(results)} {t('schemes_found')} {t('matching_text')} {t('eligible_text')}")

                cols = st.columns(2)
                for idx, scheme in enumerate(results):
                    with cols[idx % 2]:
                        scheme_id = scheme.get('id', idx)
                        is_expanded = st.session_state.expanded_schemes.get(scheme_id, False)

                        st.markdown(f"""
                        <div class="scheme-card">
                        <h3>{t("scheme_label")} {scheme.get('scheme_name', 'Unknown Scheme')}</h3>
                        <p style="color: #2E7D32; font-weight: 600;">✓ {t("eligible_text")}</p>
                        </div>
                        """, unsafe_allow_html=True)

                        with st.expander(t("view_benefits")):
                            st.write(scheme.get('benefit', 'No benefit information available'))

                        button_text = t("hide_details") if is_expanded else t("show_details")
                        if st.button(button_text, key=f"eligibility_details_{scheme_id}", use_container_width=True):
                            st.session_state.expanded_schemes[scheme_id] = not is_expanded
                            st.rerun()

                        if is_expanded:
                            st.markdown(f"""<div class="eligibility"><strong>{t("eligibility_criteria")}</strong></div>""", unsafe_allow_html=True)
                            st.write(scheme.get("eligibility", "Not Available"))

                            st.markdown(f"""<div class="documents"><strong>{t("required_documents")}</strong></div>""", unsafe_allow_html=True)
                            for doc in scheme.get('documents', []):
                                st.write(f"• {doc}")
                            st.divider()
            else:
                st.info(t("enter_criteria"))


def render_about():
    st.markdown(f"""
    <div class="hero">
    <h2 style="color: white; border: none; margin: 0;">{t("about_title")}</h2>
    <p style="color: white; margin-top: 10px;">{t("about_desc")}</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="stat-box">
        <div class="stat-number">500+</div>
        <div class="stat-label">Government Schemes</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="stat-box">
        <div class="stat-number">{len(categories)}+</div>
        <div class="stat-label">{t("categories_label")}</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="stat-box">
        <div class="stat-number">100%</div>
        <div class="stat-label">Free Access</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown(f"""
    <div class="about-card">
    <h3>{t("mission_title")}</h3>
    <p>{t("mission_text")}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"<div class='about-card'><h3>{t('what_we_offer')}</h3>", unsafe_allow_html=True)

    cols = st.columns(2)
    with cols[0]:
        st.markdown(t("database_text"))
    with cols[1]:
        st.markdown(t("details_text"))

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="about-card">
    <h3>{t("coverage_title")}</h3>
    <p>{t("coverage_text")}</p>
    """, unsafe_allow_html=True)

    coverage_cols = st.columns(2)
    with coverage_cols[0]:
        st.markdown(t("coverage_left"))
    with coverage_cols[1]:
        st.markdown(t("coverage_right"))

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"<div class='about-card'><h3>{t('available_categories')}</h3>", unsafe_allow_html=True)

    cat_cols = st.columns(3)
    for idx, cat in enumerate(categories):
        with cat_cols[idx % 3]:
            st.markdown(f"""
            <div style="background: #F5F5F5; padding: 12px; border-radius: 8px; 
                        border-left: 4px solid #1F6AA5; margin-bottom: 10px;">
            {idx + 1}. <strong>{cat['name']}</strong>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"<div class='about-card'><h3>{t('key_features')}</h3>", unsafe_allow_html=True)

    feature_cols = st.columns(2)
    with feature_cols[0]:
        st.markdown(t("features_left"))
    with feature_cols[1]:
        st.markdown(t("features_right"))

    st.markdown("</div>", unsafe_allow_html=True)

    st.divider()

    st.markdown(f"""
    <div class="about-card">
    <h3>{t("data_sources")}</h3>
    <p>{t("data_sources_text")}</p>
    <p style="color: #666; font-size: 14px;">
    <strong>{t("disclaimer")}</strong> {t("disclaimer_text")}
    </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="about-card">
    <h3>{t("getting_started")}</h3>
    <p>{t("getting_started_steps")}</p>
    </div>
    """, unsafe_allow_html=True)


# Main routing
if t("nav_home") in page or page == t("nav_home"):
    render_home()
elif t("nav_browse") in page or page == t("nav_browse"):
    render_browse_schemes()
elif t("nav_search") in page or page == t("nav_search"):
    render_search()
elif t("nav_about") in page or page == t("nav_about"):
    render_about()

# Enhanced Footer
st.markdown(f"""
<div class="footer">

<hr class="footer-divider">

<h4>{t("footer_title")}</h4>

<p>{t("footer_desc")}</p>

<p style="font-size: 14px; margin-top: 15px; opacity: 0.85;">
{t("footer_tagline")}
</p>

<hr class="footer-divider">

<p style="font-size: 13px; opacity: 0.8;">
{t("footer_credit")}<br>
{t("footer_notice")}
</p>

</div>
""", unsafe_allow_html=True)