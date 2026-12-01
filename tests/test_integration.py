from src.models import Apartment
from src.manager import Manager
from src.models import ApartmentSettlement, Parameters


def test_load_data():
    parameters = Parameters()
    manager = Manager(parameters)
    assert isinstance(manager.apartments, dict)
    assert isinstance(manager.tenants, dict)
    assert isinstance(manager.transfers, list)
    assert isinstance(manager.bills, list)

    for apartment_key, apartment in manager.apartments.items():
        assert isinstance(apartment, Apartment)
        assert apartment.key == apartment_key

def test_tenants_in_manager():
    parameters = Parameters()
    manager = Manager(parameters)
    assert len(manager.tenants) > 0
    names = [tenant.name for tenant in manager.tenants.values()]
    for tenant in ['Jan Nowak', 'Adam Kowalski', 'Ewa Adamska']:
        assert tenant in names

def test_if_tenants_have_valid_apartment_keys():
    parameters = Parameters()
    manager = Manager(parameters)
    assert manager.check_tenants_apartment_keys() == True

    manager.tenants['tenant-1'].apartment = 'invalid-key'
    assert manager.check_tenants_apartment_keys() == False


def test_create_apartment_settlement():
    manager = Manager(Parameters())

    settlement_with_bills = manager.create_apartment_settlement(
        'apart-polanka', 2025, 1
    )
    assert isinstance(settlement_with_bills, ApartmentSettlement)
    assert settlement_with_bills.apartment == 'apart-polanka'
    assert settlement_with_bills.month == 1
    assert settlement_with_bills.year == 2025
    assert settlement_with_bills.total_rent_pln == 0.0
    assert settlement_with_bills.total_bills_pln == 910.0
    assert settlement_with_bills.total_due_pln == -910.0

    settlement_without_bills = manager.create_apartment_settlement(
        'apart-polanka', 2025, 2
    )
    assert isinstance(settlement_without_bills, ApartmentSettlement)
    assert settlement_without_bills.apartment == 'apart-polanka'
    assert settlement_without_bills.month == 2
    assert settlement_without_bills.year == 2025
    assert settlement_without_bills.total_rent_pln == 0.0
    assert settlement_without_bills.total_bills_pln == 0.0
    assert settlement_without_bills.total_due_pln == 0.0