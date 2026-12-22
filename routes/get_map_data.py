from fastapi import APIRouter, HTTPException, Depends
from psycopg.rows import dict_row
from db.connection import get_connection
from models.user import get_user_by_id
from routes.get_me import get_me
from routes.get_user import get_user_id
from utils.auth import get_current_user, get_optional_user_id



map_router = APIRouter(prefix='/map')

@map_router.get("")
def get_20_closest_users(user_id=Depends(get_optional_user_id)):
    '''fetch the top 20 geographically closest users to display on the map '''
    
    coords = {}
    if user_id is None:
        coords = {'lat':51.4779,'long':-0.0015}     # coords of the Greenwich Meridian
    else:
        user = get_user_id(user_id)['user']
        coords = {'lat':user['lat'],'long':user['long']}   # try to get user from auth endpoint, otherwise use default

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cursor:    
            cursor.execute(
                'SELECT id, username, address, lat, long FROM users '\
                'WHERE is_public '\
                'ORDER BY SQRT((POWER(%s-long,2))+(POWER(%s-lat,2))) '\
                'LIMIT 21',
                (coords['long'],coords['lat'])
            )
            results = cursor.fetchall()
            for user in results:
                print(user['id'])
            if user_id and user_id != results[0]['id']:     # If auth'd user not included in results
                results = [                                 # (because their account is private),
                    {                                       # put them in first list position anyway
                        'id':user_id,
                        'username':user['name'],
                        'address':user['address'],
                        'lat':user['lat'],
                        'long':user['long'],
                        'public': False
                    },
                    *results[:-1]
                ]
            return {'users': results}       # NB: first user returned will be the auth'd user
    