from setuptools import setup, find_packages

setup(
    name='AutomationabhisheksPBT-pythonfalse11',
    version='1.0',
    packages=find_packages(include=['automationabhishekspbtpythonfalse11*']),
    description='AutomationabhisheksPBT-pythonfalse11',
    install_requires=[
        'prophecy-libs==2.1.8'
    ],
    entry_points={
        'console_scripts': [
            'main = automationabhishekspbtpythonfalse11.pipeline:main',
        ],
    },
    data_files=[(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require={
        'test': ['pytest', 'pytest-html'],
    }
)