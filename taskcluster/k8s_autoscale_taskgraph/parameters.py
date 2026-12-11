import subprocess


def get_decision_parameters(graph_config, parameters):
    if (
        parameters["tasks_for"] == "github-push"
        and parameters["head_ref"] == "refs/heads/production"
        and parameters["level"] == "3"
    ):
        _ensure_on_main(parameters["head_rev"])


def _ensure_on_main(rev):
    subprocess.run(["git", "fetch", "origin", "main"], check=True)
    if subprocess.run(["git", "merge-base", "--is-ancestor", rev, "FETCH_HEAD"]).returncode != 0:
        raise Exception(f"Refusing to deploy {rev} to production. It's not on main")
