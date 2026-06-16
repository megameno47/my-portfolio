
import flet as ft
import os
import flet_video as ftv

PRIMARY = "#FBBF24"
BG = "#111827"
CARD = "#1F2937"

def section(title, content):
    return ft.Container(
        content=ft.Column(
            [
                ft.Text(
                    title,
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),
                content,
            ],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        ),
        padding=20,
        bgcolor=CARD,
        border_radius=15,
        expand=True,
    )

def home():
    return ft.Column(
        [

            # Profile Picture
            ft.Row(
                [
                    ft.Container(
                        width=200,
                        height=200,
                        border_radius=100,
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                      border=ft.Border(
    top=ft.BorderSide(4, PRIMARY),
    bottom=ft.BorderSide(4, PRIMARY),
    left=ft.BorderSide(4, PRIMARY),
    right=ft.BorderSide(4, PRIMARY),
),

                        content=ft.Image(
                            src="assets/profile.png",
                            width=200,
                            height=200,
                            fit="cover",
                        ),
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),

            ft.Divider(height=20, color="transparent"),

            # Name
            ft.Text(
                "👋 Ndiili Megameno Ndilimeke",
                size=40,
                weight=ft.FontWeight.BOLD,
                color="white",
                text_align=ft.TextAlign.CENTER,
            ),

            # Student Title
            ft.Text(
                "⚡ Second-Year Electrical Engineering Student",
                size=20,
                color=PRIMARY,
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Text(
                "🏫 Jose Eduardo dos Santos University",
                size=16,
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Text(
                "🆔 Student Number: 225057069",
                size=16,
                text_align=ft.TextAlign.CENTER,
            ),

            ft.Divider(height=10, color="transparent"),

            # Group Badge
            ft.Row(
                [
                    ft.Container(
                        bgcolor=PRIMARY,
                        border_radius=20,
                        padding=12,

                        content=ft.Text(
                            "👥 Group 9 • Pavement_Watch",
                            color="black",
                            weight=ft.FontWeight.BOLD,
                        ),
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
            ),

            ft.Divider(height=20, color="transparent"),

            # Introduction
            ft.Text(
                "💡 Welcome to my Portfolio. I am a dedicated Electrical Engineering student with a strong interest in technology, innovation, and problem-solving. Through my academic studies and participation in the Pavement_Watch project, I have gained valuable experience in teamwork, technical research, and software development. This portfolio highlights my achievements, project contributions, MATLAB certifications, and the technical concepts I have learned throughout my engineering journey.",
                size=16,
                text_align=ft.TextAlign.CENTER,
            ),

        ],
        spacing=10,
        scroll=ft.ScrollMode.AUTO,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
    )

def about():
    return section(
        "About Me",

        ft.Column(
            [
                ft.Text(
                    "⚡ Hello! I'm Ndiili Megameno N, a second-year Electrical Engineering student at Jose Eduardo dos Santos University. "
                    "I am passionate about technology, innovation, and solving real-world engineering challenges. "
                    "My academic journey has equipped me with a strong foundation in electrical systems, circuit analysis, engineering mathematics, and modern computational tools."
                ),

                ft.Text(
                    "🎯 My goal is to continuously develop my technical and problem-solving abilities while contributing to projects that improve lives through engineering solutions."
                ),

                ft.Text(
                    "🔧 Technical Skills",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),

                ft.Text("⚙️ Circuit Analysis & Electrical Measurements"),
                ft.Text("⚡ Three-Phase Power Systems"),
                ft.Text("🔌 Electrical Machines & Power Systems"),
                ft.Text("📊 MATLAB & Engineering Computation"),
                ft.Text("🐍 Python Programming"),
                ft.Text("💻 Software Development Fundamentals"),
                ft.Text("📈 Engineering Mathematics"),
                ft.Text("🔍 Technical Problem Solving"),
                ft.Text("📋 Technical Documentation & Reporting"),

                ft.Text(
                    "🌟 Personal Strengths",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),

                ft.Text("🤝 Teamwork and Collaboration"),
                ft.Text("🧠 Critical Thinking"),
                ft.Text("🎯 Attention to Detail"),
                ft.Text("📚 Continuous Learning"),
                ft.Text("🚀 Adaptability and Innovation"),
                ft.Text("💡 Analytical Problem Solving"),

                ft.Text(
                    "⚡ As an aspiring Electrical Engineer, I am committed to continuous learning, professional growth, and applying engineering knowledge to create practical and impactful solutions."
                ),
            ]
        )
    )

def timeline():

    return section(
        "📅 Project Timeline",

        ft.Column(
            [

                ft.Text(
                    "This timeline outlines my participation and contributions as a member of Group 9 (Pavement_Watch) during the development of the project.",
                    size=16,
                ),

                ft.Divider(),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "🗓️ Week 1 – Project Introduction",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text("• Joined Group 9 (Pavement_Watch)."),
                            ft.Text("• Reviewed project requirements and objectives."),
                            ft.Text("• Familiarized myself with the purpose and functionality of the application."),
                        ]
                    )
                ),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "🗓️ Week 2 – Research & Learning",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text("• Researched Firebase and cloud database technologies."),
                            ft.Text("• Explored GPS and location-based services."),
                            ft.Text("• Participated in project discussions and idea sharing."),
                        ]
                    )
                ),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "🗓️ Week 3 – Project Review",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text("• Reviewed the application's progress."),
                            ft.Text("• Evaluated interface design and functionality."),
                            ft.Text("• Suggested areas for improvement."),
                        ]
                    )
                ),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "🗓️ Week 4 – Minor Contributions",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text("• Assisted with small edits and refinements."),
                            ft.Text("• Reviewed project content and presentation."),
                            ft.Text("• Contributed feedback during development discussions."),
                        ]
                    )
                ),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "🗓️ Week 5 – Testing & Feedback",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text("• Tested application functionality."),
                            ft.Text("• Reported issues and suggested improvements."),
                            ft.Text("• Verified that system features operated correctly."),
                        ]
                    )
                ),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "🗓️ Week 6 – Project Review & Documentation",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text("• Participated in final project reviews."),
                            ft.Text("• Assisted with documentation and presentation preparation."),
                            ft.Text("• Reflected on technical concepts learned during the project."),
                        ]
                    )
                ),

                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=15,

                    content=ft.Column(
                        [
                            ft.Text(
                                "💡 Reflection",
                                size=20,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "Although my contributions focused mainly on small edits, testing, and feedback, the Pavement_Watch project provided valuable exposure to software development, cloud databases, GPS-based systems, teamwork, and project management. Working within a large team improved my communication, collaboration, and problem-solving skills while giving me practical insight into the development of real-world engineering applications."
                            ),
                        ]
                    )
                ),

            ],
            spacing=15,
        ),
    )

import flet as ft
import os

def matlab():

    certificates = []

    folder = "assets/matlab"

    if os.path.exists(folder):

        files = [
            f for f in os.listdir(folder)
            if f.lower().endswith((".jpg", ".jpeg", ".png"))
        ]

        for i in range(0, len(files), 2):

            row_cards = []

            for file in files[i:i+2]:

                row_cards.append(

                    ft.Container(
                        expand=True,
                        bgcolor=CARD,
                        border_radius=15,
                        padding=15,

                        content=ft.Column(
                            [
                                ft.Text(
                                    "🏆 MATLAB Certificate",
                                    size=18,
                                    weight=ft.FontWeight.BOLD,
                                    color=PRIMARY,
                                ),

                                ft.Image(
                                    src=f"{folder}/{file}",
                                    width=500,
                                    height=400,
                                ),

                                ft.Text(
                                    file.replace(".png", "")
                                        .replace(".jpg", "")
                                        .replace(".jpeg", ""),
                                    size=14,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                    )

                )

            certificates.append(
                ft.Row(
                    controls=row_cards,
                    spacing=20,
                )
            )

    return section(
        "🏆 MATLAB Achievement Hub",

        ft.Column(
            [
                ft.Text(
                    f"Certificates Earned: {len(files)}",
                    size=18,
                    color=PRIMARY,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "MathWorks Learning Center Achievements",
                    size=16,
                ),

                ft.Divider(),

                *certificates,
            ]
        )
    )
def blog():

    video_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "assets", "blog", "video.mp4")
    )

    return section(
        "📝 Confidence in Concepts",

        ft.Column(
            [

                ft.Text(
                    "This section highlights some of the key concepts I learned during the development of the Pavement Watch application and throughout my Electrical Engineering studies.",
                    size=16,
                ),

                ft.Divider(),

                # PROJECT DEMO VIDEO

                ft.Container(
                    bgcolor=CARD,
                    border_radius=15,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "🎥 Project Demonstration Video",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "A short walkthrough of the Pavement Watch application and my contributions to the project."
                            ),

                            ft.Container(
                                border_radius=12,
                                clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                content=ftv.Video(
                                    playlist=[
                                        ftv.VideoMedia(video_path),
                                    ],
                                    aspect_ratio=16 / 9,
                                    fill_color=ft.Colors.BLACK,
                                    autoplay=False,
                                    show_controls=True,
                                    on_error=lambda e: print("Video error:", e.data),
                                ),
                            ),

                        ]
                    ),
                ),

                # BLOG 1

                ft.Container(
                    bgcolor=CARD,
                    border_radius=15,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "🔥 Backend Development & Firebase",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "Concept Learned: Backend Development and Cloud Databases",
                                weight=ft.FontWeight.BOLD,
                                size=18,
                            ),

                            ft.Text(
                                "During the development of Pavement Watch, I learned how backend systems manage data storage, authentication, and communication between users and the application."
                            ),

                            ft.Text(
                                "Firebase provides cloud-based services that allow reports, user information, and maintenance updates to be stored securely and synchronized in real time."
                            ),

                            ft.Text(
                                "This concept helped me understand how modern applications handle data efficiently while supporting multiple users simultaneously."
                            ),

                            ft.TextButton(
                                "🎥 Learn Firebase Fundamentals",
                                url="https://www.youtube.com/watch?v=9kRgVxULbag",
                            ),
                        ]
                    ),
                ),

                # BLOG 2

                ft.Container(
                    bgcolor=CARD,
                    border_radius=15,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "📍 GPS and Geolocation Services",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "Concept Learned: Location-Based Services",
                                weight=ft.FontWeight.BOLD,
                                size=18,
                            ),

                            ft.Text(
                                "Pavement Watch relies on GPS technology to determine the precise location of road defects such as potholes and damaged sidewalks."
                            ),

                            ft.Text(
                                "Through this concept, I learned how applications use latitude and longitude coordinates to identify locations accurately and assist field workers in locating reported issues."
                            ),

                            ft.Text(
                                "Geolocation services improve maintenance efficiency and reduce response times."
                            ),

                            ft.TextButton(
                                "🎥 Learn About GPS Technology",
                                url="https://www.youtube.com/watch?v=TkGM4d8P7aA",
                            ),
                        ]
                    ),
                ),

                # BLOG 3

                ft.Container(
                    bgcolor=CARD,
                    border_radius=15,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "👥 User Roles and Access Control",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "Concept Learned: Role-Based Access Control (RBAC)",
                                weight=ft.FontWeight.BOLD,
                                size=18,
                            ),

                            ft.Text(
                                "One important concept used in Pavement Watch is role-based access control, which ensures that different users have different permissions within the system."
                            ),

                            ft.Text(
                                "Citizens submit reports, administrators review and assign reports, and field workers update repair progress."
                            ),

                            ft.Text(
                                "This concept taught me how software systems can improve security and organization by controlling access based on user responsibilities."
                            ),

                            ft.TextButton(
                                "🎥 Learn About RBAC",
                                url="https://www.youtube.com/watch?v=F-sFp_AvHc8",
                            ),
                        ]
                    ),
                ),

                # BLOG 4

                ft.Container(
                    bgcolor=CARD,
                    border_radius=15,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "⚡ Three-Phase Power Systems",
                                size=24,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "Concept Learned: Three-Phase Electrical Power Distribution",
                                weight=ft.FontWeight.BOLD,
                                size=18,
                            ),

                            ft.Text(
                                "As an Electrical Engineering student, I have learned that three-phase systems are widely used in power generation, transmission, and industrial applications because they provide a constant and efficient supply of electrical power."
                            ),

                            ft.Text(
                                "In a balanced Y-connected system, the relationship between line voltage and phase voltage is:"
                            ),

                            ft.Text(
                                "VL = √3 × Vph",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "Where VL is the line voltage and Vph is the phase voltage."
                            ),

                            ft.Text(
                                "Understanding three-phase systems has strengthened my knowledge of electrical power networks and industrial electrical installations."
                            ),

                            ft.TextButton(
                                "🎥 Learn About Three-Phase Systems",
                                url="https://www.youtube.com/watch?v=4oRT7PoXSS0",
                            ),
                        ]
                    ),
                ),

            ],
            spacing=20,
        ),
    )
def github():

    return section(
        "💻 GitHub Evidence",

        ft.Column(
            [

                ft.Text(
                    "This section provides evidence of my participation in the development of the Pavement_Watch project through GitHub activity and project contributions.",
                    size=16,
                ),

                ft.Divider(),

                # GitHub Profile
                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "🔗 GitHub Profile",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.TextButton(
                                "github.com/megameno47",
                                url="https://github.com/megameno47",
                            ),

                        ]
                    )
                ),

                # Commit History Screenshot
                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "📈 Commit History",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "The screenshot below shows my GitHub contribution history for the Pavement_Watch project."
                            ),

                            ft.Image(
                                src="assets/github/commits.png",
                                width=700,
                                height=350,
                                fit="contain",
                            ),

                        ]
                    )
                ),

                # Contribution Summary
                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "📝 Contribution Summary",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "My GitHub contributions demonstrate my participation in the development of the Pavement_Watch project through code updates, testing, and collaborative improvements. These commits reflect my engagement in the team's workflow and my commitment to delivering a functional and reliable application."
                            ),

                        ]
                    )
                ),

                # Impact Summary
                ft.Container(
                    bgcolor=CARD,
                    border_radius=12,
                    padding=20,

                    content=ft.Column(
                        [

                            ft.Text(
                                "🚧 Impact Summary",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=PRIMARY,
                            ),

                            ft.Text(
                                "As a member of Group 9 (Pavement_Watch), I contributed to project refinement through testing, feedback, and minor improvements. My involvement supported the development of a mobile solution that enables citizens to report road and pavement defects efficiently, helping improve communication between the public, administrators, and field workers."
                            ),

                        ]
                    )
                ),

            ],
            spacing=20,
        ),
    )

def contact():
    return section(
        "📬 Contact Me",

        ft.Column(
            [
                ft.Text(
                    "Thank you for visiting my portfolio! Feel free to connect with me regarding academic projects, engineering discussions, collaborations, or opportunities.",
                    size=16,
                ),

                ft.Divider(),

                ft.Text(
                    "📧 Email",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),

                ft.Text(
                    "ndiilimegameno@gmail.com",
                    size=16,
                ),

                ft.Text(
                    "💬 WhatsApp",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),

                ft.Text(
                    "+264 81 287 9021",
                    size=16,
                ),

                ft.Text(
                    "💻 GitHub",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),

                ft.Text(
                    "github.com/megameno47",
                    size=16,
                ),

                ft.Text(
                    "⚡ Electrical Engineering Student",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=PRIMARY,
                ),

                ft.Text(
                    "Jose Eduardo dos Santos University",
                    size=16,
                ),

                ft.Divider(),

                ft.Text(
                    "🚀 Always learning, building, and growing through engineering and technology.",
                    italic=True,
                ),
            ]
        )
    )

def main(page: ft.Page):
    page.title = "Ndiili Megameno's Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = BG

    page.theme = ft.Theme(
        font_family="Segoe UI"
    )

    content = ft.Container(expand=True)

    pages = [home, about, timeline, matlab, blog, github, contact]

    def nav_change(e):
        content.content = pages[e.control.selected_index]()
        page.update()

    
    rail = ft.NavigationRail(
        selected_index=0,
        extended=True,
        min_width=100,
        min_extended_width=240,
        group_alignment=-0.8,
        bgcolor=CARD,
        on_change=nav_change,
        destinations=[
            ft.NavigationRailDestination(
                icon=ft.Icons.HOME,
                label="🏠 Home"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.PERSON,
                label="👤 About"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.TIMELINE,
                label="📅 Timeline"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.SCHOOL,
                label="🏆 MATLAB"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.ARTICLE,
                label="📝 Blog"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.CODE,
                label="💻 GitHub"
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.CONTACT_MAIL,
                label="📬 Contact"
            ),
        ],
    )

    content.content = home()

    page.add(ft.Row([rail, ft.VerticalDivider(), content], expand=True))

ft.run(main)
