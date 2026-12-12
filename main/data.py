"""
All of the site's content lives here, as plain Python.

Everything below comes from Nirmal Thapa's LinkedIn profile. To change
the site's text, edit this file; the templates only display it.
"""

import copy

PERSON = {
    "name": "Nirmal Thapa",
    "first_name": "Nirmal",
    "role": "Chief Academic Officer",
    "org": "Islington College",
    "also": "Director of Quality and Alignment at Innovate Nepal Group",
    "email": "nirmal.thapa@islingtoncollege.edu.np",
    "linkedin": "https://www.linkedin.com/in/nirmal-thapa-252808152",
    "last_name": "Thapa",
    "photo_alt": "Nirmal Thapa seated at his desk, working on a laptop",
}

# Default wording for the headings and small texts on the page.
# (A *phrase* in the intro is highlighted on the page.)
SITE_TEXT = {
    "intro": "Started in *the software industry*, worked in *the retail industry* and now works in *the education industry*.",
    "meta_description": "Nirmal Thapa is the Chief Academic Officer at Islington College. His career runs from software development through retail to academic leadership.",
    "career_heading": "From software to academic leadership",
    "profile_heading": "Skills, education and certifications",
    "achievements_heading": "Achievements",
    "contact_heading": "Write to me",
    "contact_lead": "Pick a topic and your own email app opens with the subject already filled in.",
    "years_label": "Years since first role",
    "industries_label": "Industries",
    "organisations_label": "Organisations",
    "roles_label": "Roles held",
}

ACHIEVEMENTS = []

# Set to None to remove the credit line from the footer.
BUILDER_CREDIT = "Designed and built by Pranav Sharma"

# Year of his first role (Blue Muffin Studio, Feb 2014). Used for the "years" counter.
FIRST_YEAR = 2014

# Short facts shown under the introduction. icon = cap | book | briefcase | compass
HERO_FACTS = [
    {"icon": "cap", "title": "MBA, London Metropolitan University", "meta": "2018 – 2020"},
    {"icon": "book", "title": "Lecturer and Course Leader, Herald College Kathmandu", "meta": "2018 – 2025"},
    {"icon": "briefcase", "title": "Chief Operating Officer, Innovate Nepal Group", "meta": "2022 – 2025"},
]

# The two floating cards beside his photo.
FLOAT_CARDS = [
    {"icon": "briefcase", "title": "Chief Academic Officer", "meta": "Islington College, since May 2025"},
    {"icon": "compass", "title": "Director of Quality and Alignment", "meta": "Innovate Nepal Group, since March 2025"},
]

# Scrolling strip of skills and subjects (all from his profile).
MARQUEE_SKILLS = [
    "Educational Leadership", "Group Policy", "Data Analytics", "Software Engineering",
    "Global Business IT and E-commerce", "Advance System Analysis", "Agile project management",
    "Laravel PHP framework", "Final Year Project coordination",
]

ERAS = [
    {
        "key": "software",
        "name": "Software",
        "years": "2014 – 2016",
        "gloss": "Project management and web development.",
        "entries": [
            {
                "org": "Hazesoft Pvt. Ltd.",
                "dates": "Mar 2014 – Oct 2016",
                "roles": [
                    {
                        "title": "Project Manager",
                        "points": [
                            "Finalised project requirements and met with clients.",
                            "Supervised each project through its whole development lifecycle using agile project management methods.",
                            "Wrote core code and structured databases.",
                        ],
                    }
                ],
            },
            {
                "org": "Blue Muffin Studio",
                "dates": "Feb 2014 – Oct 2016",
                "roles": [
                    {
                        "title": "Software Developer",
                        "points": ["Part-time web application developer."],
                    }
                ],
            },
            {
                "org": "Islington College",
                "dates": "Jun – Aug 2016",
                "roles": [
                    {
                        "title": "Software Development Trainer",
                        "points": ["Trainer for the Laravel PHP framework."],
                    }
                ],
            },
        ],
    },
    {
        "key": "retail",
        "name": "Retail",
        "years": "2016 – 2019",
        "gloss": "CEO of Dokaan.",
        "entries": [
            {
                "org": "Dokaan",
                "dates": "Oct 2016 – Feb 2019",
                "roles": [{"title": "CEO", "points": []}],
            },
        ],
    },
    {
        "key": "education",
        "name": "Education",
        "years": "2018 – present",
        "gloss": "Lecturer, course leader, COO and now Chief Academic Officer.",
        "entries": [
            {
                "org": "Herald College Kathmandu",
                "dates": "Nov 2018 – Apr 2025",
                "roles": [
                    {
                        "title": "Lecturer",
                        "dates": "Nov 2018 – Apr 2025",
                        "points": [
                            "Global Business IT and E-commerce",
                            "Software Engineering",
                            "Advance System Analysis",
                            "Final Year Project (FYP) Coordinator",
                        ],
                    },
                    {
                        "title": "Personal Academic Tutor (PAT)",
                        "dates": "Jan 2019 – Oct 2019",
                        "points": [],
                    },
                    {
                        "title": "Project Coordinator (Final Year Project) / Project Module Leader",
                        "dates": "Mar 2019 – Aug 2022",
                        "points": [],
                    },
                    {
                        "title": "Course Leader, BSc IT",
                        "dates": "Sep 2019 – May 2024",
                        "points": [],
                    },
                ],
            },
            {
                "org": "Innovate Nepal Group",
                "dates": "Oct 2022 – Present",
                "roles": [
                    {
                        "title": "Chief Operating Officer",
                        "dates": "Oct 2022 – Feb 2025",
                        "points": [],
                    },
                    {
                        "title": "Director of Quality and Alignment",
                        "dates": "Mar 2025 – Present",
                        "points": ["Ensuring quality and consistency across ING companies."],
                    },
                ],
            },
            {
                "org": "Islington College",
                "dates": "May 2025 – Present",
                "current": True,
                "roles": [{"title": "Chief Academic Officer (CAO)", "points": []}],
            },
        ],
    },
]

TOP_SKILLS = [
    {"name": "Educational Leadership", "icon": "compass"},
    {"name": "Group Policy", "icon": "users"},
    {"name": "Data Analytics", "icon": "chart"},
]

EDUCATION = [
    {
        "degree": "Master of Business Administration (MBA)",
        "field": "Business Administration and Management, General",
        "school": "London Metropolitan University",
        "years": "2018 – 2020",
    },
    {
        "degree": "Bachelor's degree",
        "field": "Computer Science",
        "school": "London Metropolitan University",
        "years": "2013 – 2015",
    },
]

CERTIFICATIONS = [
    "Introducing AWS Educate Pathways and Badges in the classroom",
    "Embedding AWS Educate Pathways into Courses",
    "AWS Public Sector Seminar Online",
    "Anxiety and Stress",
]

# Each topic opens the visitor's own email app with the subject and a short
# starting message filled in. icon = users | link | spark
CONTACT_TOPICS = [
    {
        "label": "Academic collaboration",
        "hint": "Programmes, partnerships and projects",
        "icon": "users",
        "subject": "Academic collaboration",
        "body": "Dear Mr. Thapa,\n\nI found your portfolio and would like to talk about an academic collaboration.\n\nKind regards,\n",
    },
    {
        "label": "Industry partnership",
        "hint": "Work with the college and its students",
        "icon": "link",
        "subject": "Industry partnership",
        "body": "Dear Mr. Thapa,\n\nI found your portfolio and would like to talk about a partnership with the college.\n\nKind regards,\n",
    },
    {
        "label": "Say hello",
        "hint": "Anything else",
        "icon": "spark",
        "subject": "Hello from your portfolio",
        "body": "Dear Mr. Thapa,\n\n",
    },
]


def build_timeline():
    """Flatten the eras into a list the timeline template can walk through.

    Each era becomes a heading item; each entry alternates left and right.
    """
    items, n = [], 0
    for era in copy.deepcopy(ERAS):
        items.append({"kind": "era", "era": era})
        for entry in era["entries"]:
            for role in entry["roles"]:
                role.setdefault("dates", "")
            items.append({"kind": "entry", "entry": entry, "side": "left" if n % 2 == 0 else "right"})
            n += 1
    return items


def organisations():
    """Every organisation he has worked with or studied at, once each, in order."""
    seen = []
    for era in ERAS:
        for entry in era["entries"]:
            if entry["org"] not in seen:
                seen.append(entry["org"])
    seen.append("London Metropolitan University")
    return seen
