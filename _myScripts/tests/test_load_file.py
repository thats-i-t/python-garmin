import os
import sys

parent_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, parent_dir)
from load_file import load_file 

# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\12096285518.tcx'
# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\19231618856.tcx'
# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\12127224328.tcx'
# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\13135606633.tcx'
# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\13467482915.tcx'
# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\19782084793.tcx'
# file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\19802439786.tcx'
file = 'D:\Privat\Projekte\Garmin\python-garminconnect\_database_oli\\12127224328.tcx'

df = load_file(file)