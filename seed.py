
from app import app
from models import db, Scheme


sample_schemes = [

    # ==========================================
    # EXISTING SCHEMES
    # ==========================================

    {
        "title": "Startup India Seed Fund Scheme",
        "ministry": "DPIIT",
        "description": "Financial assistance for proof of concept, prototype development, product trials and commercialization through approved incubators. Grant support can be up to ₹20 lakh and debt support up to ₹50 lakh.",
        "sector": "All Sectors",
        "funding_type": "Grant and Debt",
        "max_funding": 5000000,
        "eligible_stages": "Idea, Validation, Early Stage",
        "eligibility": "DPIIT recognition and other official scheme conditions apply.",
        "official_url": "https://seedfund.startupindia.gov.in/"
    },

    {
        "title": "Pradhan Mantri MUDRA Yojana",
        "ministry": "Ministry of Finance",
        "description": "Loans for eligible micro and small business enterprises. Tarun Plus provides loans up to ₹20 lakh to eligible borrowers who have successfully repaid a previous Tarun loan.",
        "sector": "Small Business",
        "funding_type": "Business Loan",
        "max_funding": 2000000,
        "eligible_stages": "Early Stage, Growth",
        "eligibility": "Subject to lender requirements. Tarun Plus has additional eligibility conditions.",
        "official_url": "https://www.mudra.org.in/"
    },

    {
        "title": "Stand-Up India",
        "ministry": "Government of India",
        "description": "Bank financing initiative for eligible women and SC/ST entrepreneurs establishing greenfield enterprises.",
        "sector": "All Sectors",
        "funding_type": "Bank Loan",
        "max_funding": 10000000,
        "eligible_stages": "Idea, Early Stage",
        "eligibility": "Eligibility depends on entrepreneur category and applicable scheme rules. Verify current application availability.",
        "official_url": "https://www.standupmitra.in/"
    },


    # ==========================================
    # NEW SCHEME 4
    # ==========================================

    {
        "title": "NIDHI PRAYAS 2.0",
        "ministry": "Department of Science and Technology",
        "description": "Supports innovators and startups in developing prototypes and transforming innovative ideas into practical products. Standard PRAYAS Centres can support up to ₹20 lakh, while Advanced PRAYAS Centres can support up to ₹40 lakh.",
        "sector": "All Sectors",
        "funding_type": "Prototype Grant",
        "max_funding": 2000000,
        "eligible_stages": "Idea, Validation, Early Stage",
        "eligibility": "Innovators and startups must apply through participating PRAYAS Centres and satisfy programme conditions.",
        "official_url": "https://nidhi.dst.gov.in/prayas2-0/"
    },


    # ==========================================
    # NEW SCHEME 5
    # ==========================================

    {
        "title": "Biotechnology Ignition Grant (BIG)",
        "ministry": "BIRAC - Department of Biotechnology",
        "description": "Provides early-stage grant-in-aid to innovative biotechnology startups for proof of concept development and commercialization-oriented research. Support can reach ₹50 lakh.",
        "sector": "Biotechnology",
        "funding_type": "Research Grant",
        "max_funding": 5000000,
        "eligible_stages": "Idea, Validation, Early Stage",
        "eligibility": "Eligible Indian biotechnology startups and innovators must meet BIRAC guidelines and call requirements.",
        "official_url": "https://birac.nic.in/big.php"
    },


    # ==========================================
    # NEW SCHEME 6
    # ==========================================

    {
        "title": "Prime Minister's Employment Generation Programme (PMEGP)",
        "ministry": "Ministry of MSME",
        "description": "Credit-linked subsidy programme supporting eligible individuals in establishing new micro-enterprises in manufacturing and service sectors.",
        "sector": "Small Business",
        "funding_type": "Subsidy Linked Bank Loan",
        "max_funding": None,
        "eligible_stages": "Idea, Early Stage",
        "eligibility": "Subject to project cost limits, applicant contribution, subsidy category and bank approval.",
        "official_url": "https://www.kviconline.gov.in/pmegpeportal/"
    },


    # ==========================================
    # NEW SCHEME 7
    # ==========================================

    {
        "title": "Credit Guarantee Scheme for Startups (CGSS)",
        "ministry": "DPIIT / NCGTC",
        "description": "Provides credit guarantee support to eligible lending institutions financing DPIIT-recognized startups. The revised guarantee limit is up to ₹20 crore per eligible borrower.",
        "sector": "All Sectors",
        "funding_type": "Credit Guarantee",
        "max_funding": None,
        "eligible_stages": "Early Stage, Growth",
        "eligibility": "DPIIT recognition and lender assessment are required. The guarantee is provided to lending institutions, not directly to startups.",
        "official_url": "https://www.startupindia.gov.in/content/sih/en/credit-guarantee-scheme-for-startups.html"
    },


    # ==========================================
    # NEW SCHEME 8
    # ==========================================

    {
        "title": "Credit Guarantee Fund Trust for Micro and Small Enterprises (CGTMSE)",
        "ministry": "Ministry of MSME and SIDBI",
        "description": "Provides credit guarantee coverage to eligible lending institutions for loans extended to eligible micro and small enterprises.",
        "sector": "Small Business",
        "funding_type": "Credit Guarantee",
        "max_funding": None,
        "eligible_stages": "Early Stage, Growth",
        "eligibility": "Eligible micro and small enterprises must obtain credit through participating lending institutions.",
        "official_url": "https://www.cgtmse.in/"
    },


    # ==========================================
    # NEW SCHEME 9
    # ==========================================

    {
        "title": "Technology Incubation and Development of Entrepreneurs (TIDE 2.0)",
        "ministry": "Ministry of Electronics and Information Technology",
        "description": "Promotes technology entrepreneurship through financial and technical support provided via participating incubators, particularly for AI, IoT, robotics and blockchain startups.",
        "sector": "Technology",
        "funding_type": "Incubation and Financial Support",
        "max_funding": None,
        "eligible_stages": "Idea, Validation, Early Stage",
        "eligibility": "Startups must approach participating TIDE 2.0 incubation centres and meet their selection conditions.",
        "official_url": "https://msh.meity.gov.in/schemes/tide"
    },


    # ==========================================
    # NEW SCHEME 10
    # ==========================================

    {
        "title": "Atal Innovation Mission (AIM)",
        "ministry": "NITI Aayog",
        "description": "Government initiative promoting innovation and entrepreneurship through incubation centres, innovation challenges, mentorship and ecosystem development.",
        "sector": "All Sectors",
        "funding_type": "Incubation and Innovation Support",
        "max_funding": None,
        "eligible_stages": "Idea, Validation, Early Stage",
        "eligibility": "Programme-specific eligibility and application availability apply.",
        "official_url": "https://aim.gov.in/"
    },


    # ==========================================
    # NEW SCHEME 11
    # ==========================================

    {
        "title": "iDEX ADITI Scheme",
        "ministry": "Ministry of Defence",
        "description": "Supports development of strategically important defence and aerospace technologies through challenge-based innovation grants. Eligible projects may receive grants up to ₹25 crore.",
        "sector": "Defence",
        "funding_type": "Innovation Grant",
        "max_funding": 250000000,
        "eligible_stages": "Idea, Validation, Early Stage, Growth",
        "eligibility": "Eligible startups, companies and innovators must participate in relevant defence innovation challenges and meet programme conditions.",
        "official_url": "https://idex.gov.in/"
    },


    # ==========================================
    # NEW SCHEME 12
    # ==========================================

    {
        "title": "AgriSURE Fund",
        "ministry": "Ministry of Agriculture and Farmers Welfare / NABARD",
        "description": "Investment fund supporting startups working in agriculture and rural development, including agritech, food processing, animal husbandry and agricultural supply chains.",
        "sector": "Agriculture",
        "funding_type": "Equity Investment",
        "max_funding": None,
        "eligible_stages": "Early Stage, Growth",
        "eligibility": "Investment is subject to fund evaluation, investment criteria and applicable regulations. Funding is not guaranteed.",
        "official_url": "https://nabventures.in/agrisure.aspx"
    },


    # ==========================================
    # NEW SCHEME 13
    # ==========================================

    {
        "title": "Startup India Fund of Funds",
        "ministry": "DPIIT / SIDBI",
        "description": "Government-backed fund-of-funds initiative that invests through eligible alternative investment funds, which subsequently invest in startups.",
        "sector": "All Sectors",
        "funding_type": "Indirect Equity Investment",
        "max_funding": None,
        "eligible_stages": "Early Stage, Growth",
        "eligibility": "Startups seek investment from participating AIFs rather than applying directly to the fund-of-funds.",
        "official_url": "https://www.startupindia.gov.in/"
    }

]


# ==========================================
# INSERT OR UPDATE DATABASE RECORDS
# ==========================================

with app.app_context():

    try:

        for item in sample_schemes:

            existing = Scheme.query.filter_by(
                title=item["title"]
            ).first()

            if existing:

                # Update existing scheme details
                for key, value in item.items():
                    setattr(existing, key, value)

            else:

                # Insert new scheme
                new_scheme = Scheme(**item)
                db.session.add(new_scheme)

        db.session.commit()

        print("\n===================================")
        print("GOVERNMENT SCHEMES UPDATED SUCCESSFULLY")
        print("===================================")

        print("Total schemes:", Scheme.query.count())

        for scheme in Scheme.query.order_by(Scheme.id).all():
            print(f"{scheme.id}. {scheme.title}")

    except Exception as error:

        db.session.rollback()

        print("Error inserting schemes:", error)
