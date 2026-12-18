from routes.get_map_data import get_20_closest_users
from tests.test_patch_is_public import make_token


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
    auth_headers = {'Authorization': f'Bearer {make_token(51)}'}
    results = client.get("api/map",headers=auth_headers).json()['users']
    assert results[0]['id'] == 51        # user 50 should register as closest to themselves; user 50 has id 51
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

def test_get_map_data_returns_only_public_users(client):
    auth_headers = {'Authorization': f'Bearer {make_token(50)}'}    # make users 50 and 52 private - closest to user 51
    client.patch("/api/me/privacy", json={"is_public": False}, headers=auth_headers)
    auth_headers = {'Authorization': f'Bearer {make_token(52)}'}
    client.patch("/api/me/privacy", json={"is_public": False}, headers=auth_headers)
    auth_headers = {'Authorization': f'Bearer {make_token(51)}'}
    results = client.get("api/map",headers=auth_headers).json()['users']
    assert not 52 in [r['id'] for r in results]
    assert not 50 in [r['id'] for r in results]

def test_get_map_data_returns_authd_user_at_start_of_list_even_when_their_account_is_private(client):
    auth_headers = {'Authorization': f'Bearer {make_token(51)}'}    # make users 50 and 52 private - closest to user 51
    client.patch("/api/me/privacy", json={"is_public": False}, headers=auth_headers)
    results = client.get("api/map",headers=auth_headers).json()['users']
    assert len(results) == 21
    assert results[0]['id'] == 51


