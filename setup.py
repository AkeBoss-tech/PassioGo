from setuptools import setup, find_packages

with open("README.md", 'r', encoding='utf-8') as f:
	long_description = f.read()

with open("requirements.txt", "r", encoding='utf-8') as fh:
    requires = [line.strip() for line in fh.read().splitlines() if line.strip() and not line.startswith('#')]

setup(
	name='PassioGo',
	version="0.2.2",
	description="An unofficial API for Passio Go",
	long_description=long_description,
	long_description_content_type='text/markdown',
	author='Andrei Thuler',
	author_email='info@andreithuler.com',
	url="https://github.com/athuler/PassioGo",
	packages=find_packages(exclude=['tests', 'tests.*', 'docs', 'docs.*']),
	install_requires=requires,
	python_requires='>=3.8',
	license='MIT',
	classifiers=[
		'Development Status :: 4 - Beta',
		'Intended Audience :: Developers',
		'Programming Language :: Python :: 3',
		'Programming Language :: Python :: 3.8',
		'Programming Language :: Python :: 3.9',
		'Programming Language :: Python :: 3.10',
		'Programming Language :: Python :: 3.11',
		'Programming Language :: Python :: 3.12',
		'Operating System :: OS Independent',
		'Topic :: Software Development :: Libraries :: Python Modules',
	],
	keywords=['passio', 'transit', 'api', 'transportation', 'bus', 'tracking'],
	project_urls={
		'Documentation': 'https://passiogo.readthedocs.io/',
		'GitHub': 'https://github.com/athuler/PassioGo',
		'Sponsor': 'https://github.com/sponsors/athuler',
		'Changelog': 'https://github.com/athuler/PassioGo/blob/main/CHANGELOG.md',
	},
)