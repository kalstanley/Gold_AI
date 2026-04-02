from setuptools import setup, find_packages

setup(
    name="Gold-AI",
    version="1.0.0",
    description="XAUUSD Scalp Trading AI with MT5 Integration",
    author="kalstanley",
    packages=find_packages(),
    install_requires=[
        "MetaTrader5>=5.0.45",
        "python-dotenv>=1.0.0",
        "pandas>=2.0.3",
        "numpy>=1.24.3",
        "pytz>=2023.3",
    ],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "gold-ai=trading_bot:main",
        ],
    },
)