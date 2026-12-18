from db.connection import get_connection
from fastapi import APIRouter, HTTPException
from routes.get_collection import get_from_discogs

feed_router = APIRouter(prefix="/feed", tags=["feed"])


@feed_router.get("")
def get_feed():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT urc.entry_id, u.username, urc.record_id, urc.date_added
        FROM users_record_collections as urc
    cursor.execute("""
        SELECT urc.entry_id, u.username, u.id, urc.record_id, urc.date_added FROM users_record_collections as urc
        JOIN users as u
        ON u.id = urc.user_id
        WHERE u.is_public
        ORDER BY date_added DESC
        LIMIT 5; 
        """)  # Decide how many posts we want on feed, currently 5

    rows = cursor.fetchall()
    cursor.close()
    conn.close()

    feed_items = []

    for row in rows:
        entry_id, username, user_id, record_id, date_added = row
        try:
            vinyl = get_from_discogs(record_id)
        except HTTPException:
            vinyl = None
            # how to handle if getting one of the records fail,
            # display that feed item but with failed to load or just not display the feed item at all?

        feed_items.append(
            {
                "id": entry_id,
                "user": username,
                "user_id": user_id,
                "date_added": date_added,
                "vinyl": vinyl,
            }
        )
        # eventually return username rather than user_id once that is added to db
    return feed_items
