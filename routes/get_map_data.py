from fastapi import APIRouter, HTTPException, Depends
from psycopg.rows import dict_row
from db.connection import get_connection
from routes.get_me import get_me
from utils.auth import get_current_user



map_router = APIRouter(prefix='/map')

@map_router.get("")
def get_20_closest_users():
    '''fetch the top 20 geographically closest users to display on the map '''
    coords = {}
    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:    
            try:
                user = get_current_user()
                coords = {'lat':user['lat'],'long':user['long']}   # try to get user from auth endpoint, otherwise use default
            except:
                coords = {'lat':51.4779,'long':-0.0015}     # coords of the Greenwich Meridian
            cursor.execute(
                'SELECT * FROM users '\
                'ORDER BY SQRT((POWER(%s-long,2))+(POWER(%s-lat,2))) '\
                'LIMIT 20',
                (coords['long'],coords['lat'])
                )
            results = cursor.fetchall()
            return {'users': results}
    