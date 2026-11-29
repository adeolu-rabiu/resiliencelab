import unittest

from unittest.mock import patch

import validate_cmdb


class TestCMDBValidator(unittest.TestCase):

    def test_valid_cmdb_passes(self):
        with patch.object(validate_cmdb, "load_yaml") as mock_load:
            mock_load.side_effect = [
                {
                    "assets": [
                        {
                            "id": "SRV-001",
                            "name": "dc01",
                            "type": "server",
                            "trust": "North",
                            "role": "Domain controller",
                            "os": "Windows Server",
                            "owner": "Infrastructure Team",
                            "criticality": "C1",
                            "recovery_priority": 1,
                            "rto_hours": 1,
                            "rpo_hours": 0.25,
                            "phase_built": "Phase 2",
                            "depends_on": [],
                        }
                    ]
                },
                {
                    "flows": [
                        {
                            "id": "F01",
                            "source": "dc01",
                            "destination": "dc01",
                            "protocol": "TCP",
                            "ports": [53],
                            "purpose": "DNS",
                        }
                    ]
                },
            ]

            self.assertTrue(validate_cmdb.validate())

    def test_unknown_dependency_fails(self):
        with patch.object(validate_cmdb, "load_yaml") as mock_load:
            assets = {
                "assets": [
                    {
                        "id": "SRV-001",
                        "name": "dc01",
                        "type": "server",
                        "trust": "North",
                        "role": "Domain controller",
                        "os": "Windows Server",
                        "owner": "Infrastructure Team",
                        "criticality": "C1",
                        "recovery_priority": 1,
                        "rto_hours": 1,
                        "rpo_hours": 0.25,
                        "phase_built": "Phase 2",
                        "depends_on": ["UNKNOWN-001"],
                    }
                ]
            }

            flows = {"flows": []}
            mock_load.side_effect = [assets, flows]

            self.assertFalse(validate_cmdb.validate())

    def test_missing_owner_fails(self):
        with patch.object(validate_cmdb, "load_yaml") as mock_load:
            asset = {
                "id": "SRV-001",
                "name": "dc01",
                "type": "server",
                "trust": "North",
                "role": "Domain controller",
                "os": "Windows Server",
                "owner": "",
                "criticality": "C1",
                "recovery_priority": 1,
                "rto_hours": 1,
                "rpo_hours": 0.25,
                "phase_built": "Phase 2",
                "depends_on": [],
            }

            mock_load.side_effect = [
                {"assets": [asset]},
                {"flows": []},
            ]

            self.assertFalse(validate_cmdb.validate())

    def test_unknown_flow_endpoint_fails(self):
        with patch.object(validate_cmdb, "load_yaml") as mock_load:
            asset = {
                "id": "SRV-001",
                "name": "dc01",
                "type": "server",
                "trust": "North",
                "role": "Domain controller",
                "os": "Windows Server",
                "owner": "Infrastructure Team",
                "criticality": "C1",
                "recovery_priority": 1,
                "rto_hours": 1,
                "rpo_hours": 0.25,
                "phase_built": "Phase 2",
                "depends_on": [],
            }

            flow = {
                "id": "F01",
                "source": "unknown-host",
                "destination": "dc01",
                "protocol": "TCP",
                "ports": [53],
                "purpose": "DNS",
            }

            mock_load.side_effect = [
                {"assets": [asset]},
                {"flows": [flow]},
            ]

            self.assertFalse(validate_cmdb.validate())


if __name__ == "__main__":
    unittest.main()
