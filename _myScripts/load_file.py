import xml.etree.ElementTree as ET
import dateutil.parser as dp
import pandas as pd
from collections import namedtuple
from pathlib import Path

print_verbose = False

NAMESPACES = {
        'ns': 'http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2',
        'ns2': 'http://www.garmin.com/xmlschemas/UserProfile/v2',
        'ns3': 'http://www.garmin.com/xmlschemas/ActivityExtension/v2',
        'ns4': 'http://www.garmin.com/xmlschemas/ProfileExtension/v1',
        'ns5': 'http://www.garmin.com/xmlschemas/ActivityGoals/v1'
    }

def read_column_if_exists(trackpoint, fieldname):
    # retval = namedtuple('retval', ['x', 'y'])
    retval = ET.Element("dummy")
    retval.text = '0'
    tmp = trackpoint.find('ns:' + fieldname, NAMESPACES) 
    if tmp is not None:
        retval = tmp
    return retval

def load_file(file, flagLoadAll=True):
    
    if print_verbose:
        print("Requested data from " + file + "...")
    
    if not file.endswith(".tcx"):
        raise ValueError("Wrong file type")
    
    tmpPath = Path(file)        
    pklFile = Path(str(tmpPath.with_name(tmpPath.stem)) + ".pkl")
    
    # if 0:
    if pklFile.exists():
        if print_verbose:
            print("pkl file exists. Loading " + str(pklFile))
        df = pd.read_pickle(pklFile)
        
    else:  
        print("pkl file does not exist. Creating " + str(pklFile) + "...")
        
        tree = ET.parse(file)
        root = tree.getroot()
        run = root[0][0]
                    
        data_list = []
        flagValid = False
    
        for lap in enumerate(run.findall('ns:Lap', NAMESPACES)):
            if lap[1].find('ns:Track', NAMESPACES) is None:
                continue
            for tp in lap[1].find('ns:Track', NAMESPACES).findall('ns:Trackpoint', NAMESPACES):  
                dataFound = True                      
                data = {}
                data['Time'] = dp.parse(read_column_if_exists(tp, 'Time').text)
                
                tmp = read_column_if_exists(tp, 'Position')                
                try:
                    data['Latitude'] = float(tmp[0].text)
                    data['Longitude'] = float(tmp[1].text)
                    flagValid = True
                except:
                    data['Latitude'] = float("nan")
                    data['Longitude'] = float("nan")
                    flagValid = False
                    
                data['Elevation'] = round(float(read_column_if_exists(tp, 'AltitudeMeters').text), 4)
                data['Distance'] = round(float(read_column_if_exists(tp, 'DistanceMeters').text), 2)
                
                try:
                    data['Heart_rate'] = int(read_column_if_exists(tp, 'HeartRateBpm')[0].text)
                except:
                    None
                    
                tmp = read_column_if_exists(tp, 'Extensions')
                try:
                    data['Speed'] = round(float(tmp[0][0].text), 3)
                    data['Cadence'] = int(read_column_if_exists(tp, 'Extensions')[0][1].text) #Cadence is recorded in Garmin as half the number most people use
                except:
                    None

                data_list.append(data)
                
        df = pd.DataFrame(data_list)
        df['Sport'] = run.attrib['Sport']
        df['flagValid'] = flagValid
        df['DurationSeconds'] = float(run.find('ns:Lap', NAMESPACES).find('ns:TotalTimeSeconds', NAMESPACES).text)
        
        if 'Latitude' in df.columns and 'Longitude' in df.columns:
            df = df.dropna(subset=['Latitude', 'Longitude'])
            
        df.to_pickle(pklFile)
        df = pd.read_pickle(pklFile)
            
    if len(df) == 0:
        df = False
    elif len(df) > 0 and not df['flagValid'].iloc[0]:
        df = False
        
    return df
                