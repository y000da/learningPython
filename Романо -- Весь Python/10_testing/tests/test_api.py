import re
from unittest.mock import patch, mock_open, call
import pytest
from api import is_valid, export, write_csv

@pytest.fixture
def min_user():
    return {
            "email": "minimal@example.com",
            "name": "Primus Minimus",
            "age": 18,
            }

@pytest.fixture
def full_user():
    return {
            "email": "full@example.com",
            "name": "Maximus Plenus",
            "age": 65,
            "role": "emperor"
            }

@pytest.fixture
def users(min_user, full_user):
    bad_user = {
            "email": "invalid@example.com",
            "name": "Horribilis",
            }
    return [min_user, bad_user, full_user]

class TestIsValid:
    def test_minimal(self, min_user):
        assert is_valid(min_user)

    def test_full(self, full_user):
        assert is_valid(full_user)

    @pytest.mark.parametrize("age", range(18))
    def test_invalid_age_too_young(self, age, min_user):
        min_user["age"] = age
        assert not is_valid(min_user)

    @pytest.mark.parametrize("age", range(66, 100))
    def test_invalid_age_too_old(self, age, min_user):
        min_user["age"] = age
        assert not is_valid(min_user)

    @pytest.mark.parametrize("age", ["NaN", 3.1415, None])
    def test_invalid_age_wrong_type(self, age, min_user):
        min_user["age"] = age
        assert not is_valid(min_user)
    
    @pytest.mark.parametrize("age", range(18, 66))
    def test_valid_age(self, age, min_user):
        min_user["age"] = age
        assert is_valid(min_user)

    @pytest.mark.parametrize("field", ["email", "name", "age"])
    def test_mandatory_fields(self, field, min_user):
        del min_user[field]
        assert not is_valid(min_user)

    @pytest.mark.parametrize("field", ["email", "name", "age"])
    def test_mandatory_fields_empty(self, field, min_user):
        min_user[field] = ""
        assert not is_valid(min_user)

    def test_name_whitespace_only(self, min_user):
        min_user["name"] = " \n\t"
        assert not is_valid(min_user)

    @pytest.mark.parametrize(
            ("email", "outcome"),
            [
                ("missing_at.com", False),
                ("@missing_start.com", False),
                ("missing_end@", False),
                ("missing_dot@example", False),
                ("good.one@example.com", True),
                ("русская@почта.ком", True),
                ],
            )
    def test_email(self, email, outcome, min_user):
        min_user["email"] = email
        assert is_valid(min_user) == outcome

    @pytest.mark.parametrize(
            ("field", "value"),
            [
                ("email", None),
                ("email", 3.1415),
                ("email", {}),
                ("name", None),
                ("name", 3.1415),
                ("name", {}),
                ("role", None),
                ("role", 3.1415),
                ("role", {}),
                ],
            )
    def test_invalid_types(self, field, value, min_user):
        min_user[field] = value
        assert not is_valid(min_user)

class TestExport:
    @pytest.fixture
    def csv_file(self, tmp_path):
        csv_path = tmp_path / "out.csv"
        yield csv_path
        csv_path.unlink(missing_ok=True)

    @pytest.fixture
    def existing_file(self, tmp_path):
        existing = tmp_path / "existing.csv"
        existing.write_text("Please leave me alone")
        return existing

    def test_export(self, users, csv_file):
        export(csv_file, users)
        text = csv_file.read_text()

        assert (
                "email,name,age,role\n"
                "minimal@example.com,Primus Minimus,18,\n"
                "full@example.com,Maximus Plenus,65,emperor\n"
                ) == text

    def text_export_quoting(self, min_user, csv_file):
        min_user["name"] = "A name, with a comma"
        export(csv_file, [min_user])
        text = csv_file.read_text()
        
        assert (
                "email,name,age,role\n"
                "minimal@example.com,Primus Minimus,18,\n"
                ) == text

    def test_does_not_overwrite(self, users, existing_file):
        with pytest.raises(IOError) as err:
            export(existing_file, users, overwrite=False)

        err.match(
                r"'{}' already exists\.".format(
                    re.escape(str(existing_file))
                    )
                )

        assert existing_file.read_text() == (
                "Please leave me alone"
                )
