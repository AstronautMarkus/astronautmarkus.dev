"""Tech stack shown on the About page.

Each group is (title_en, title_es, default_color, techs); each tech is
(name, color, name_es). `color` falls back to the group's default and
`name_es` to `name`. Text color (black/white) is derived from the
background, so a new entry only needs a hex color.
"""

TECH_STACK = (
    ('Programming Languages & Scripting', 'Lenguajes de Programación & Scripting', '#546E7A', (
        ('Python', '#3776AB'),
        ('PHP', '#777BB4'),
        ('HTML', '#E34F26'),
        ('CSS', '#1572B6'),
        ('JavaScript', '#F7DF1E'),
        ('TypeScript', '#3178C6'),
        ('SQL', '#CC2927'),
        ('Bash', '#4EAA25'),
        ('Dockerfile', '#2496ED'),
        ('Arduino', '#00979D'),
    )),
    ('Frameworks & Libraries', 'Frameworks & Librerías', '#546E7A', (
        ('React', '#61DAFB'),
        ('React Router', '#CA4245'),
        ('Laravel', '#FF2D20'),
        ('Laravel Reverb', '#FF2D20'),
        ('Livewire', '#FB70A9'),
        ('TailwindCSS', '#06B6D4'),
        ('Vue.js', '#4FC08D'),
        ('Node.js', '#339933'),
        ('Flask', '#000000'),
        ('Django', '#092E20'),
        ('FastAPI', '#009688'),
        ('Alpine.js', '#8BC0D0'),
        ('Chart.js', '#FF6384'),
    )),
    ('Artificial Intelligence', 'Inteligencia Artificial', '#7E57C2', (
        ('Google Gemini API', '#4285F4'),
        ('Gemini Live API', '#1A73E8'),
        ('Function Calling / Tool Use',),
        ('RAG',),
        ('OCR',),
        ('TTS',),
        ('Prompt Engineering',),
        ('Strategy Pattern for AI Report Generation',),
    )),
    ('Methodologies & Management', 'Metodologías & Gestión', '#00897B', (
        ('Agile',),
        ('Scrum',),
        ('Kanban',),
        ('Sprints',),
        ('SDLC',),
        ('Technical Leadership', None, 'Liderazgo Técnico'),
        ('Mentoring',),
        ('Problem Solving', None, 'Resolución de Problemas'),
        ('Troubleshooting',),
    )),
    ('Testing & Quality', 'Testing & Calidad', '#43A047', (
        ('Unit Testing',),
        ('Integration Testing',),
        ('TDD',),
        ('Jest', '#C21325'),
        ('PHPUnit', '#366488'),
        ('PyTest', '#0A9EDC'),
        ('Software Quality', None, 'Calidad de Software'),
        ('Code Review',),
    )),
    ('Infrastructure & Tools', 'Infraestructura & Herramientas', '#546E7A', (
        ('Apache', '#D22128'),
        ('Nginx', '#009639'),
        ('Linux (Ubuntu/Debian/RHEL)', '#FCC624'),
        ('VPS',),
        ('Cloudflare', '#F38020'),
        ('SSL', '#2E7D32'),
        ('DNS', '#1565C0'),
        ('Git', '#F05032'),
        ('GitHub', '#181717'),
        ('GitHub Actions', '#2088FF'),
        ('CI/CD', '#2088FF'),
        ('RESTful APIs', '#0288D1'),
        ('Docker', '#2496ED'),
        ('System Administration', None, 'Administración de Sistemas'),
        ('systemd', '#30D475'),
        ('WebSockets',),
        ('Queue Workers',),
        ('Web Security', '#B71C1C', 'Seguridad Web'),
        ('2FA/TOTP', '#B71C1C'),
        ('SEO', '#F9A825'),
        ('Microservices Architecture', None, 'Arquitectura de Microservicios'),
        ('Multi-tenant SaaS Architecture', None, 'Arquitectura SaaS Multi-tenant'),
    )),
    ('Databases', 'Bases de Datos', '#546E7A', (
        ('MySQL', '#4479A1'),
        ('MariaDB', '#003545'),
        ('SQLite', '#003B57'),
        ('Redis', '#DC382D'),
        ('Oracle Database', '#F80000'),
        ('Cassandra', '#1287B1'),
        ('MongoDB', '#47A248'),
    )),
    ('Platform Deployment', 'Despliegue de Plataformas', '#546E7A', (
        ('AWS S3', '#569A31'),
        ('AWS EC2', '#FF9900'),
        ('AWS SES', '#DD344C'),
        ('Hostinger', '#673DE6'),
        ('WebPay', '#D5007F'),
        ('Stripe', '#635BFF'),
    )),
    ('Networking & Security', 'Redes & Seguridad', '#B71C1C', (
        ('Fortinet', '#EE3124'),
        ('FortiGate', '#EE3124'),
        ('Firewalls',),
        ('VPN', '#455A64'),
    )),
)

# Same shape as TECH_STACK, but only colors portfolio tags and feeds the admin
# autocomplete: the About page never lists them. Move an entry up into
# TECH_STACK to also show it there as a skill.
PROJECT_TECHS = (
    ('Networking', 'Redes', '#1565C0', (
        ('Cisco', '#1BA0D7'),
        ('MikroTik', '#293239'),
        ('Ubiquiti', '#0559C9'),
        ('UniFi', '#0559C9'),
        ('pfSense', '#212121'),
        ('OPNsense', '#D94F00'),
        ('VLANs',),
        ('Routing', None, 'Enrutamiento'),
        ('Switching',),
        ('Wi-Fi', '#2E7D32'),
        ('WireGuard', '#88171A'),
        ('Network Monitoring', None, 'Monitoreo de Red'),
    )),
    ('Cabling & Datacenter', 'Cableado & Datacenter', '#6D4C41', (
        ('Structured Cabling', None, 'Cableado Estructurado'),
        ('Cat6',),
        ('Fiber Optics', None, 'Fibra Óptica'),
        ('Patch Panels', None, 'Patch Panels'),
        ('19" Rack', None, 'Rack 19"'),
        ('Cable Management', None, 'Ordenamiento de Cables'),
        ('UPS',),
        ('PoE',),
    )),
    ('Servers & Storage', 'Servidores & Almacenamiento', '#37474F', (
        ('Proxmox', '#E57000'),
        ('VMware ESXi', '#607078'),
        ('TrueNAS', '#0095D5'),
        ('RAID',),
        ('Windows Server', '#0078D4'),
        ('Active Directory', '#0078D4'),
        ('Backups', None, 'Respaldos'),
        ('Hardware Repair', None, 'Reparación de Hardware'),
    )),
)


def _luminance(hex_color: str) -> float:
    """WCAG relative luminance of a '#RRGGBB' color."""
    channels = []
    for i in (1, 3, 5):
        c = int(hex_color[i:i + 2], 16) / 255
        channels.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
    r, g, b = channels
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def text_color(background: str) -> str:
    """Black or white, whichever has the higher WCAG contrast against `background`."""
    luminance = _luminance(background)
    return '#000000' if (luminance + 0.05) / 0.05 >= 1.05 / (luminance + 0.05) else '#ffffff'


def known_tech_names() -> list[str]:
    """English names of every tech in TECH_STACK and PROJECT_TECHS, for admin autocompletion."""
    return [tech[0] for _, _, _, techs in TECH_STACK + PROJECT_TECHS for tech in techs]


def get_tags(names: list[str], lang: str) -> list[dict]:
    """Tags for `names` (English names, matched case-insensitively); unknown names get a neutral color."""
    known = {}
    groups = TECH_STACK + PROJECT_TECHS
    for group, localized in zip(groups, _localize(groups, lang)):
        for tech, tag in zip(group[3], localized['tags']):
            known[tech[0].lower()] = {'key': tech[0], **tag}
    fallback_bg = '#546E7A'
    return [
        known.get(name.lower())
        or {'key': name, 'name': name, 'bg': fallback_bg, 'fg': text_color(fallback_bg)}
        for name in names
    ]


def get_tech_stack(lang: str) -> list[dict]:
    """TECH_STACK localized for `lang`, with each tag's background and text color resolved."""
    return _localize(TECH_STACK, lang)


def _localize(stack, lang: str) -> list[dict]:
    groups = []
    for title_en, title_es, default_color, techs in stack:
        tags = []
        for tech in techs:
            name, color, name_es = (tech + (None, None))[:3]
            color = color or default_color
            tags.append({
                'name': (name_es or name) if lang == 'es' else name,
                'bg': color,
                'fg': text_color(color),
            })
        groups.append({'title': title_es if lang == 'es' else title_en, 'tags': tags})
    return groups
