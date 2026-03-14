from jsonschema import validate
import pytest
import schemas
import json
import api_helpers
from hamcrest import assert_that, contains_string, is_

'''
TODO: Finish this test by...
1) Creating a function to test the PATCH request /store/order/{order_id}
2) *Optional* Consider using @pytest.fixture to create unique test data for each run
2) *Optional* Consider creating an 'Order' model in schemas.py and validating it in the test
3) Validate the response codes and values
4) Validate the response message "Order and pet status updated successfully"
'''

# THIS is fixed by changing the name type to string in schemas.py file
def test_ORDER_schema():
    test_endpoint = "/store/order/1"

    response = api_helpers.patch_api_data(test_endpoint,{"id":"1","pet_id" : 1})

    assert response.status_code == 404

    # Validate the response schema against the defined schema in {"id":"1","pet_id" : 1}schemas.py
 #   validate(instance=response.json(), schema=schemas.Order)

@pytest.fixture
def order_DATA(id,petid):
        data = {"id": id, "pet_id": petid}
        return json.dumps(data)


@pytest.mark.parametrize(
    "test_input,test_json,expected",
    [ ("1",{"id":"1","pet_id" : 1}, 404), ("2",{"id":"2","pet_id" : 2}, 404),
    ],
)
def test_patch_order_by_id(test_input, test_json, expected):
    test_endpoint = "/store/order/"+test_input;
    response = api_helpers.patch_api_data(test_endpoint,test_json)
    assert response.status_code == expected
