"""Run PaperCheck in the current paper folder, accepting any figure format.

Papers are built with pdflatex, so PNG, JPG and PDF figures are fine, but
PaperCheck's graphics step asks for every figure to be an .eps file. This
drops only the problems about the extension; the rest of PaperCheck,
graphics step included, runs unchanged.

Usage, from a paper folder: python3 ../../ci/papercheck.py PID AUTHOR
"""

import glob
import os
import runpy
import sys

sys.path.insert(0, os.getcwd())
import AdassChecks

MISSING_EPS = ".eps is missing from the directory"
ABOUT_EPS = (
    "does not have a .eps extension",
    "Not all graphics files are .eps files",
    "will default to the non-eps file",
    "None of which seem to be suitable",
)


def is_about_eps(problem):
    # A figure named without an extension is also reported as a missing
    # <name>.eps when the file it defaults to is, say, <name>.png.
    if problem.endswith(MISSING_EPS):
        return bool(glob.glob(problem[: -len(MISSING_EPS)] + ".*"))
    return any(text in problem for text in ABOUT_EPS)


verify_eps = AdassChecks.VerifyEps


def verify_any_format(paper, tex_file_name=""):
    problems, warnings = [], []
    verify_eps(paper, tex_file_name, problems, warnings)
    kept = [problem for problem in problems if not is_about_eps(problem)]
    for problem in kept:
        print("**", problem, "**")
    for warning in warnings:
        print("*", warning, "*")
    return not kept and not warnings


AdassChecks.VerifyEps = verify_any_format
sys.argv = ["PaperCheck.py"] + sys.argv[1:]
runpy.run_path("PaperCheck.py", run_name="__main__")
