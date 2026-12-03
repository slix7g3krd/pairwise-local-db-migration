import pytest
import mobile.dbmigrate as mod

CASES = [
    ("dbm_transaction_atomic", (1,)),
    ("dbm_single_writer_lock", (1,)),
    ("dbm_compat_read", (1,)),
    ("dbm_downgrade_keep", (1,)),
    ("dbm_progress_report", (1,)),
    ("dbm_backup_restore", (1,)),
    ("load_dbmigrate", (1,)),
    ("build_dbmigrate", (1,)),
    ("render_dbmigrate", (1,)),
    ("validate_dbmigrate", (1,)),
    ("metrics_dbmigrate", (1,)),
    ("audit_dbmigrate", (1,)),
    ("fallback_dbmigrate", (1,)),
    ("determinism_dbmigrate", (1,)),
    ("replay_dbmigrate", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
