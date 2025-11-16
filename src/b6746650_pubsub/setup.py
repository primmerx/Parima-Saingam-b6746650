from setuptools import find_packages, setup
import os
from glob import glob
package_name = 'b6746650_pubsub'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='b6746650',
    maintainer_email='b6746650@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'b6746650_talker = b6746650_pubsub.b6746650_talker:main',
            'b6746650_listener = b6746650_pubsub.b6746650_listener:main',
        
            
        ],
    },
)
