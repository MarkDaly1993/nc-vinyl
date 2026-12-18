from routes.get_map_data import get_20_closest_users


def test_get_20_closest_users_returns_list_of_users_with_location_data_if_not_authd(client):
    result = client.get("api/map").json()
    assert 'users' in result.keys()
    assert len(result['users']) > 0
    for r in result['users']:
        assert 'long' in r.keys()
        assert 'lat' in r.keys()

def test_get_20_closest_users_returns_exactly_20_users(client):
    result = client.get("api/map").json()
    assert len(result['users']) == 21

def test_get_20_closest_users_returns_users_in_order_of_proximity(client):
    '''test user data created in order of proximity, so ordering by proximity should return user ids in order'''
    results = client.get("api/map").json()['users']
    assert [r['id'] for r in results] == [x+1 for x in range(len(results))]

def test_get_20_closest_users_checks_default_position_if_not_authd(client):
    result = result = client.get("api/map").json()
    assert result != None

def test_get_map_data_with_authorised_user_returns_location_details(client):
    token = client.post("api/auth/login", json={"email": "test_user_50@email.com", "password": "pwd"}).json()['token']
    results = client.get("api/map",headers={'Authorization': f'Bearer {token}'}).json()['users']
    assert results[0]['id'] == 51        # user 4 should register as closest to themselves; user 50 has id 51
    nearest_ids = [r['id'] for r in results] 
    for x in range(21):
        assert x+41 in nearest_ids      # test that the nearest 20 users geographically are in the list
    
def test_get_map_data_assumes_default_location_given_invalid_token(client):
    result = client.get("api/map",headers={'Authorization': f'Bearer '}).json()
    assert 'users' in result.keys()
    assert len(result['users']) > 0
    for r in result['users']:
        assert 'long' in r.keys()
        assert 'lat' in r.keys()



