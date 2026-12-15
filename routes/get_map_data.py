from fastapi import APIRouter, HTTPException, Depends
from psycopg.rows import dict_row
from db.connection import get_connection
from routes.get_me import get_me
from utils.auth import get_current_user



map_router = APIRouter(prefix='/map')

@map_router.get("")
def get_20_closest_users():
    coords = []
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:    
            try:
                user = get_me().user
                print(user)
                cursor.execute('SELECT long, lat FROM users WHERE id = %s',(user['user_id'],))
                coords = cursor.fetchone()
            except:
                coords = {'lat':51.4779,'long':-0.0015}      # coords of the Greenwich Meridian
            cursor.execute('SELECT * FROM users ORDER BY SQRT(ABS((POWER(%s-long,2))+(POWER(%s-lat,2)))) LIMIT 20',(coords['long'],coords['lat']))
            results = cursor.fetchall()
            for r in results:
                print(r)
            return {'users': results}
    