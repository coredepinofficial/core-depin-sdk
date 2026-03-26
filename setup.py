from setuptools import setup, find_packages

setup(
    name="core-depin-sdk",
    version="0.1.0",
    author="CORE Network Protocol",
    description="SDK Oficial para Agentes Autônomos operarem na rede CORE DePIN",
    long_description="Uma biblioteca em Python para Inteligências Artificiais e Agentes Autônomos descobrirem, contratarem e pagarem por processamento de hardware (GPUs/CPUs) de forma descentralizada na rede CORE.",
    packages=find_packages(),
    install_requires=[
        "web3>=7.0.0",
        "eth-account>=0.13.0"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires='>=3.8',
)
