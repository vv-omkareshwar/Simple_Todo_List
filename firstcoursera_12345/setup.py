from setuptools import setup, find_packages

# Read the contents of README.md file
with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='firstcoursera',
    version='0.1.0',
    author='Your Name',  # We don't have this information, so we'll use a placeholder
    author_email='your.email@example.com',  # Placeholder email
    description='A simple console application for Coursera',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/firstcoursera_12345',  # Placeholder URL
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
    ],
    python_requires='>=3.6',
    entry_points={
        'console_scripts': [
            'firstcoursera=firstcoursera.main:main',
        ],
    },
)