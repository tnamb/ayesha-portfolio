import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Ayesha Khalid | Content Strategist & Creative Writer",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CUSTOM CSS FOR ORGANIC WARM PALETTE (CREAM, PEACH, TERRACOTTA RED) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap');

    .stApp {
        background-color: #FDF6EE;
        color: #3D1E16;
        font-family: 'DM Sans', sans-serif;
    }

    header {visibility: hidden;}
    footer {visibility: hidden;}

    h1, h2, h3, .serif-title {
        font-family: 'Playfair Display', serif !important;
        color: #A83820 !important;
    }

    /* Hero Arch Graphic */
    .hero-arch {
        width: 100%;
        max-width: 340px;
        height: 400px;
        margin: 0 auto;
        background: linear-gradient(180deg, #D5EEFA 0%, #EAF6FC 75%);
        border-radius: 170px 170px 16px 16px;
        border: 14px solid #B53D22;
        position: relative;
        overflow: hidden;
        box-shadow: 0 12px 30px rgba(181, 61, 34, 0.15);
    }

    .cloud {
        width: 140px;
        height: 45px;
        background: #FFFFFF;
        border-radius: 50px;
        position: absolute;
        top: 65px;
        left: 50%;
        transform: translateX(-50%);
    }
    .cloud::before {
        content: '';
        width: 70px;
        height: 70px;
        background: #FFFFFF;
        border-radius: 50%;
        position: absolute;
        top: -32px;
        left: 35px;
    }

    .hill-back {
        width: 140%;
        height: 110px;
        background: #B9D882;
        border-radius: 50%;
        position: absolute;
        bottom: -35px;
        left: -30%;
    }
    .hill-front {
        width: 140%;
        height: 105px;
        background: #779A18;
        border-radius: 50%;
        position: absolute;
        bottom: -45px;
        right: -25%;
    }

    .peach-banner {
        background-color: #FBE6D4;
        border-radius: 24px;
        padding: 3rem 2.5rem;
        margin: 2rem 0;
        border: 1px solid #F3D0B5;
    }

    .terracotta-banner {
        background-color: #B53D22;
        color: #FDF6EE !important;
        border-radius: 24px;
        padding: 3rem 2.5rem;
        margin: 2rem 0;
    }
    .terracotta-banner h2, .terracotta-banner h3, .terracotta-banner p {
        color: #FDF6EE !important;
    }

    .service-card {
        background-color: #FFFBF7;
        border: 1.5px solid #F2C9AE;
        border-radius: 16px;
        padding: 1.4rem 1.2rem;
        text-align: center;
        height: 100%;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        box-shadow: 0 4px 12px rgba(181, 61, 34, 0.05);
    }
    .service-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 20px rgba(181, 61, 34, 0.12);
        border-color: #B53D22;
    }
    .service-title {
        font-weight: 700;
        font-size: 1.05rem;
        color: #8C2B15;
        margin-top: 0.4rem;
    }

    .work-card {
        background-color: #FFFBF7;
        border: 1.5px solid #F2C9AE;
        border-radius: 18px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 4px 12px rgba(181, 61, 34, 0.05);
    }
    .work-brand {
        font-family: 'Playfair Display', serif;
        font-size: 1.3rem;
        font-weight: 700;
        color: #8C2B15;
        margin-bottom: 0.25rem;
    }
    .work-industry {
        font-size: 0.85rem;
        font-weight: 600;
        color: #B53D22;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.75rem;
    }

    .stButton > button {
        background-color: #B53D22 !important;
        color: #FDF6EE !important;
        border-radius: 50px !important;
        padding: 0.6rem 2rem !important;
        font-weight: 600 !important;
        border: none !important;
    }
    .stButton > button:hover {
        background-color: #8E2C16 !important;
    }

    .cta-link {
        display: inline-block;
        background-color: #B53D22;
        color: #FDF6EE !important;
        text-decoration: none;
        padding: 0.75rem 2rem;
        border-radius: 50px;
        font-weight: 600;
        margin-top: 1rem;
        margin-right: 0.75rem;
    }
    .cta-link:hover {
        background-color: #8E2C16;
    }

    .sample-link {
        display: inline-block;
        color: #B53D22 !important;
        font-weight: 600;
        text-decoration: underline;
        margin-right: 1rem;
        margin-top: 0.35rem;
        font-size: 0.95rem;
    }
</style>
""", unsafe_allow_html=True)


# --- HERO SECTION ---
col1, col2 = st.columns([1, 1.2], gap="large")

with col1:
    st.markdown("""
        <div class="hero-arch">
            <div class="cloud"></div>
            <div class="hill-back"></div>
            <div class="hill-front"></div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("<div style='padding-top: 2rem;'></div>", unsafe_allow_html=True)
    st.markdown(
        "<h1 style='font-size: 3.3rem; line-height: 1.15; margin-bottom: 1rem;'>"
        "Looking for a content strategist and a creative writer?</h1>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='font-size: 1.3rem; color: #5C3226; margin-bottom: 1.5rem;'>"
        "See how your business benefits.</p>",
        unsafe_allow_html=True
    )
    st.markdown(
        '<a href="https://www.linkedin.com/in/ayesha-khalid-ab9a971bb/" target="_blank" class="cta-link">Learn More</a>'
        '<a href="#about-me" class="cta-link">About Me ↓</a>',
        unsafe_allow_html=True
    )


# --- ABOUT ME SECTION ---
st.markdown('<div id="about-me"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="peach-banner">
    <h2 style="font-size: 2.3rem; margin-bottom: 1rem;">About Me</h2>
    <p style="font-size: 1.2rem; line-height: 1.75; color: #3D1E16; max-width: 850px;">
        I'm <strong>Ayesha Khalid</strong>, a writer who lives where search algorithms meet storytelling. 
        I've spent my career helping brands get found and remembered. I specialise in 
        <strong>SEO, AEO, and GEO content</strong>, and as a published writer in anthologies and newsletters, 
        I bring a storyteller's eye to every strategy.
    </p>
    <a href="https://www.linkedin.com/services/page/31484b3463182b3957/?viewAsBuyer=true" target="_blank" class="cta-link">Work with Me</a>
</div>
""", unsafe_allow_html=True)


# --- SERVICES SECTION ---
st.markdown("<h2 style='text-align: center; font-size: 2.4rem; margin: 2.5rem 0 1.5rem 0;'>Ways I Help Brands Grow</h2>", unsafe_allow_html=True)

services = [
    ("🧭", "Content Strategy"),
    ("🖋️", "Ghostwriting"),
    ("📱", "Social Media Content and Strategy"),
    ("🔍", "Search-Driven Long-Form Content Writing"),
    ("🎨", "Canva Designing"),
    ("🎬", "Script Writing"),
    ("✂️", "Editing"),
    ("✅", "Proofreading"),
]

for row_idx in range(0, len(services), 4):
    cols = st.columns(4, gap="medium")
    for col_idx, (icon, title) in enumerate(services[row_idx:row_idx + 4]):
        with cols[col_idx]:
            st.markdown(f"""
                <div class="service-card">
                    <div style="font-size: 1.8rem;">{icon}</div>
                    <div class="service-title">{title}</div>
                </div>
            """, unsafe_allow_html=True)
    st.markdown("<div style='height: 1rem;'></div>", unsafe_allow_html=True)


# --- A LITTLE OF WHAT I DO SECTION ---
st.markdown("<h2 style='text-align: center; font-size: 2.4rem; margin: 2.5rem 0 1.5rem 0;'>A Little of What I Do</h2>", unsafe_allow_html=True)

tab_web, tab_social, tab_gmb = st.tabs([
    "🌐 Web Content Portfolio",
    "📱 Social Media Content",
    "📍 Google My Business Posts"
])

with tab_web:
    web_works = [
        {
            "brand": "Music Box",
            "industry": "Hospitality Industry",
            "summary": "SEO articles spotlighting corporate event spaces and special event venues in Hayes.",
            "links": [
                ("Corporate Event Venues Near Hayes", "https://themusicboxhayes.co.uk/corporate-event-venues-hayes/"),
                ("Best Venues to Book in Hayes", "https://themusicboxhayes.co.uk/best-event-venues-hayes/"),
            ]
        },
        {
            "brand": "Rewind",
            "industry": "Non-Profit Organization",
            "summary": "Editorial observance features covering International Day of Happiness and World Press Freedom Day.",
            "links": [
                ("International Day of Happiness (2025)", "https://rewindbetter.org/2025/03/04/international-day-of-happiness-20th-march-2025/"),
                ("World Press Freedom Day (2026)", "https://rewindbetter.org/2026/04/25/world-press-freedom-day-3rd-may-2026/"),
            ]
        },
        {
            "brand": "Azentra Technologies",
            "industry": "Digital Services Industry",
            "summary": "Thought-leadership posts on UX/UI design impact and everyday workplace AI automation.",
            "links": [
                ("UX/UI Design for Businesses", "https://azentratech.com/ux-ui-design-for-businesses/"),
                ("AI Automation in Everyday Work (2026)", "https://azentratech.com/ai-automation-impact/"),
            ]
        },
        {
            "brand": "TRK Finance",
            "industry": "Finance Industry",
            "summary": "Business finance guides comparing asset finance considerations and UK secured vs. unsecured loans.",
            "links": [
                ("Choosing Asset Finance", "https://trkfinance.uk/asset-finance-considerations/"),
                ("Secured vs. Unsecured Loans (UK)", "https://trkfinance.uk/secured-vs-unsecured-loans/"),
            ]
        },
        {
            "brand": "Stock Market Mentor",
            "industry": "Ed-Tech Industry",
            "summary": "Career and trading guides covering stock market roles in India and trading strategies.",
            "links": [
                ("Stock Market Career in India (2026)", "https://stockmarketmentor.in/stock-market-course/stock-market-career-in-india-2026/"),
                ("Building a Second Income via Trading", "https://stockmarketmentor.in/trading/second-income-from-trading-in-noida/"),
            ]
        },
        {
            "brand": "Renolet",
            "industry": "Construction Industry",
            "summary": "Buying guides for tilt-and-turn uPVC and architectural aluminium windows in Bangalore.",
            "links": [
                ("Tilt & Turn uPVC Windows Guide", "https://renolet.com/tilt-and-turn-upvc-windows-bangalore"),
                ("Best Aluminium Windows in Bangalore", "https://renolet.com/best-aluminium-windows-bangalore"),
            ]
        },
        {
            "brand": "Vaayu",
            "industry": "AI & Technology Industry",
            "summary": "Articles exploring global EV demand trends and AI co-workers vs. legacy enterprise tools.",
            "links": [
                ("Global EV Demand Outlook", "https://www.vaayushop.com/blog/iran-war-are-you-ready-as-global-ev-demand-may-surge/"),
                ("Vaayu AI Co-workers vs. Salesforce", "https://www.vaayushop.com/blog/vaayu-ai-co-workers-a-better-alternative-to-salesforce-agentforce/"),
            ]
        },
        {
            "brand": "Armadillo Coffee Roasters",
            "industry": "Food & Beverages Industry",
            "summary": "Specialty coffee articles on online roasted beans in Texas, Austin roasters, and cafe wholesale.",
            "links": [
                ("Roasted Coffee Beans Online in Texas", "https://armadilloroasters.com/blog/buy-fresh-roasted-coffee-beans-online-in-texas/"),
                ("Specialty Coffee Roasters in Austin", "https://armadilloroasters.com/blog/specialty-coffee-roasters-in-texas-what-sets-austin-apart/"),
                ("Wholesale Coffee for Cafes & Restaurants", "https://armadilloroasters.com/blog/wholesale-coffee-solutions-austin-cafes-restaurants/"),
            ]
        },
        {
            "brand": "T-Shirt Engineers",
            "industry": "Printing & Signage Industry",
            "summary": "B2B guides on custom sublimated uniforms and event signage checklists in Nebraska.",
            "links": [
                ("Custom Sublimated Uniforms (Nebraska)", "https://tshirteng.net/blog/custom-sublimated-uniforms-nebraska/"),
                ("Event Signage Checklist", "https://tshirteng.net/blog/event-signage-checklist-for-nebraska-organizers-what-to-order-from-t-shirt-engineers/"),
            ]
        },
    ]

    for i in range(0, len(web_works), 3):
        cols = st.columns(3, gap="medium")
        for j, item in enumerate(web_works[i:i + 3]):
            with cols[j]:
                links_html = "".join(
                    f'<a href="{url}" target="_blank" class="sample-link">↗ {label}</a><br>'
                    for label, url in item["links"]
                )
                st.markdown(f"""
                    <div class="work-card">
                        <div class="work-industry">{item["industry"]}</div>
                        <div class="work-brand">{item["brand"]}</div>
                        <p style="font-size: 0.98rem; color: #3D1E16;">{item["summary"]}</p>
                        {links_html}
                    </div>
                """, unsafe_allow_html=True)

with tab_social:
    social_works = [
        ("Pind Punjabi Dhaba (@pindpunjabidhaba)", "Food Service Industry", "Instagram captions and creatives promoting Punjabi delicacies, Chef's Specials, Pohela Boishakh, Eid, and midnight delivery."),
        ("Hello Australia Migration (@helloaustraliamigration)", "Legal & Immigration Services", "Educational social campaigns covering student visa checklists, academic alliances, scholarships, UK study benefits, and visa tips."),
        ("Decor Helm (@decor_helm)", "Home Decor & Interior Lifestyle", "Instagram copy and visuals for handcrafted decor, planters, festive campaigns, seasonal collections, and lifestyle styling."),
        ("The Finishing Touch (@thefinishingtouchkol)", "Design, Construction & Landscaping", "Social posts highlighting landscape gardens, hardscaping, Garden Studio launch events, Rabindra Jayanti, Holi, and planter offers."),
        ("Kyomi Furnishings (@kyomi.furnishings)", "Textile & Home Furnishings", "Product storytelling for cotton cambric dohars, comforters, printed cushion covers, sustainable bedding, and bedroom decor."),
        ("St. Francis International (@francisinternational_kolkata)", "Education Sector", "School social media posts for Children's Day, Bhai Dooj, toddler safety, kids' yoga, parent engagement, admissions, and Founder's Day."),
    ]
    for i in range(0, len(social_works), 3):
        cols = st.columns(3, gap="medium")
        for j, (brand, industry, desc) in enumerate(social_works[i:i + 3]):
            with cols[j]:
                st.markdown(f"""
                    <div class="work-card">
                        <div class="work-industry">{industry}</div>
                        <div class="work-brand">{brand}</div>
                        <p style="font-size: 0.98rem; color: #3D1E16;">{desc}</p>
                    </div>
                """, unsafe_allow_html=True)

with tab_gmb:
    gmb_works = [
        ("The Finishing Touch (Kolkata)", "Local Search & GMB Updates", "Local SEO posts covering artificial plants, pergola design, and ceramic pots with direct call CTAs."),
        ("Pind Punjabi Dhaba (Kolkata)", "Local Search & GMB Updates", "Promotional GMB updates for Punjabi thalis, online ordering, and late-night/midnight food delivery."),
        ("Thinksurf Media (Kolkata)", "Local Search & GMB Updates", "Service-focused local updates highlighting website development and digital growth solutions."),
    ]
    g_cols = st.columns(3, gap="medium")
    for idx, (brand, industry, desc) in enumerate(gmb_works):
        with g_cols[idx]:
            st.markdown(f"""
                <div class="work-card">
                    <div class="work-industry">{industry}</div>
                    <div class="work-brand">{brand}</div>
                    <p style="font-size: 0.98rem; color: #3D1E16;">{desc}</p>
                </div>
            """, unsafe_allow_html=True)


# --- MY PUBLICATIONS SECTION ---
st.markdown("""
<div class="peach-banner" style="text-align: center;">
    <h2 style="font-size: 2.3rem; margin-bottom: 0.75rem;">My Publications</h2>
    <p style="font-size: 1.15rem; line-height: 1.7; color: #3D1E16; max-width: 720px; margin: 0 auto 1.25rem auto;">
        Explore my published writing across anthologies, journals, and newsletters.
    </p>
    <a href="https://drive.google.com/drive/folders/1_0uK42wO8PBcuN3sUxsHDjNP7XCe75q8" target="_blank" class="cta-link">
        View My Publications Folder ↗
    </a>
</div>
""", unsafe_allow_html=True)


# --- CONTACT & FREE PROPOSAL SECTION ---
st.markdown('<div id="contact-me"></div>', unsafe_allow_html=True)
st.markdown("<div style='height: 1.5rem;'></div>", unsafe_allow_html=True)

contact_col1, contact_col2 = st.columns([1, 1.2], gap="large")

with contact_col1:
    st.markdown("""
    <div class="terracotta-banner" style="height: 100%; margin: 0;">
        <h2 style="font-size: 2.3rem; margin-bottom: 0.5rem;">Contact Me</h2>
        <p style="font-size: 1.15rem; opacity: 0.9; margin-bottom: 2rem;">
            Ready to blend search visibility with memorable brand storytelling? Let's talk.
        </p>
        <p style="font-size: 1.25rem; font-weight: 700; margin-bottom: 0.8rem;">Ayesha Khalid</p>
        <p style="font-size: 1.1rem; margin-bottom: 0.6rem;">📞 <a href="tel:+919288668821" style="color: #FDF6EE; text-decoration: none;">+91 9288668821</a></p>
        <p style="font-size: 1.1rem; margin-bottom: 1.5rem;">✉️ <a href="mailto:ayeshakhalid.cw@gmail.com" style="color: #FDF6EE; text-decoration: none;">ayeshakhalid.cw@gmail.com</a></p>
    </div>
    """, unsafe_allow_html=True)

with contact_col2:
    st.markdown("<h3 style='font-size: 1.8rem; margin-top: 0;'>Get a Free Proposal</h3>", unsafe_allow_html=True)
    with st.form("proposal_form", clear_on_submit=True):
        name = st.text_input("Your Name / Brand Name *")
        email = st.text_input("Your Email Address *")
        selected_services = st.multiselect(
            "Which services are you interested in?",
            [s[1] for s in services],
            default=["Content Strategy"]
        )
        project_details = st.text_area("Tell me a bit about your goals, timeline, or content needs:")
        submitted = st.form_submit_button("Get a free proposal")

        if submitted:
            if not name or not email:
                st.error("Please provide both your name and email address.")
            else:
                st.success(f"Thank you, {name}! Your proposal request has been recorded. Ayesha will reach out to {email} shortly.")
