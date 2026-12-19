from datetime import date

from app.routes.main import main_bp
from app.i18n import render_localized_template
from app.utils import today
from app import db
from app.models.models import BlogPost, GuestbookEntry, PortfolioProject, SyncedSnapshot, Visit
from app.routes.main.news import FEATURED, TAGS, UPDATES

CODING_SINCE = 2022
CAFFEINE_SINCE = date(2020, 1, 1)
COFFEE_PER_DAY = 4.5  # 4-5 cups a day
MONSTERS_PER_DAY = 0.5  # guess: one can every other day


@main_bp.route('/')
def home():
    projects = (
        PortfolioProject.query
        .order_by(PortfolioProject.created_at.desc())
        .limit(4)
        .all()
    )

    latest_posts = (
        BlogPost.query
        .filter_by(published=True)
        .order_by(BlogPost.created_at.desc())
        .limit(4)
        .all()
    )

    guestbook_entries = (
        GuestbookEntry.query
        .filter_by(approved=True)
        .order_by(GuestbookEntry.created_at.desc())
        .limit(3)
        .all()
    )

    total_visits = Visit.query.count()
    caffeine_days = (today() - CAFFEINE_SINCE).days

    return render_localized_template(
        'main/home.html',
        projects=projects,
        latest_posts=latest_posts,
        guestbook_entries=guestbook_entries,
        total_visits=total_visits,
        years_coding=today().year - CODING_SINCE,
        coffee_cups=int(caffeine_days * COFFEE_PER_DAY),
        monster_cans=int(caffeine_days * MONSTERS_PER_DAY),
        github=db.session.get(SyncedSnapshot, 'github'),
        updates=UPDATES,
        tags=TAGS,
        featured=FEATURED,
    )
