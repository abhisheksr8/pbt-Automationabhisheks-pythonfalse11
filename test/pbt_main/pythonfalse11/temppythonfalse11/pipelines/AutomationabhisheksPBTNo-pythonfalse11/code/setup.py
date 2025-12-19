from setuptools import setup, find_packages

setup(
    name='AutomationabhisheksPBTNo-pythonfalse11',
    version='1.0',
    packages=find_packages(include=['automationabhishekspbtnopythonfalse11*']),
    description='AutomationabhisheksPBTNo-pythonfalse11',
    install_requires=[
        'prophecy-libs==2.1.8'
    ],
    entry_points={
        'console_scripts': [
            'main = automationabhishekspbtnopythonfalse11.pipeline:main',
        ],
    },
    data_files=[(".prophecy", [".prophecy/workflow.latest.json"])],
    extras_require={
        'test': ['pytest', 'pytest-html'],
    }
)