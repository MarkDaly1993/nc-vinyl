from routes.get_map_data import get_20_closest_users


def test_get_20_closest_users_returns_list_of_users_with_location_data_if_not_authd():
    result = get_20_closest_users()
    assert 'users' in result.keys()
    assert len(result['users']) > 0
    for r in result['users']:
        assert 'long' in r.keys()
        assert 'lat' in r.keys()

def test_get_20_closest_users_returns_exactly_20_users():
    result = get_20_closest_users()
    assert len(result['users']) == 20

def test_get_20_closest_users_returns_users_in_order_of_proximity():
    '''test user data created in order of proximity, so ordering by proximity should return user ids in order'''
    results = get_20_closest_users()['users']
    assert [r['id'] for r in results] == [x+1 for x in range(len(results))]

def test_get_20_closest_users_checks_default_position_if_not_authd():
    result = get_20_closest_users()
    assert result != None