import json
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_zero_float_verification_suite():
    script = REPO_ROOT / "scripts" / "verify_quantum_divergence_sync.py"
    res = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(REPO_ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    assert "ZERO_FLOAT_AST_CLEAN" in res.stdout
    assert "ALL 6 VERIFICATION LAYERS PASSED!" in res.stdout
    cert = json.loads((REPO_ROOT / "data" / "verification_certificate.json").read_text(encoding="utf-8"))
    assert cert["ast_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert cert["ast_audit"]["violations"] == 0
    assert cert["master_beta_petz_monge"]["beta_1_SO3"]["exact_zero_diff"] is True
    assert cert["master_beta_petz_monge"]["beta_2_SU3"]["exact_zero_diff"] is True
    assert cert["master_beta_petz_monge"]["beta_4_Sp3"]["exact_zero_diff"] is True
    assert cert["pure_state_power_fidelity"]["symbolic_u_p_verified"] is True
    assert cert["qubit_bures_and_jsd"]["qubit_jsd_chain_rule_verified"] is True
    assert cert["real_rebit_c5_fourier"]["H4_exact_match"] is True
