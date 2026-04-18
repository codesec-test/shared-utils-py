from setuptools import setup

setup(
    name="shared-utils-py",
    version="1.0.0",
    description="Shared utilities for codesec-test apps (intentional vulns)",
    packages=["shared_utils"],
    install_requires=["PyMySQL==1.1.0"],
)
