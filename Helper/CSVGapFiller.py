import pandas as pd
import datetime
import time
from Helper.AddressInformationCollector import AddressInformationCollector
from Helper.AddressChooser import AddressChooser

class CSVGapFiller:

    def __init__(self, df):
        self.df = df
        self.last_openstreetmap_request_time = None
        self.address_information_collector = AddressInformationCollector()
        self.address_chooser = AddressChooser()

    def fill(self):
        longitude_column = self.get_column_name(self.df, "longitude")
        latitude_column = self.get_column_name(self.df, "latitude")
        district_column = self.get_column_name(self.df, "stadtteil")
        borough_column = self.get_column_name(self.df, "bezirk")
        postcode_column = self.get_column_name(self.df, "plz")
        
        for i, row in self.df.iterrows():
            
            if not row[longitude_column] or not row[latitude_column]:
                self.sleep()
                selected_address = self.get_address(row)
                if selected_address:
                    row[longitude_column] = selected_address.longitude
                    row[latitude_column] = selected_address.latitude
                    row[borough_column] = selected_address.borough
                    row[district_column] = selected_address.suburb
                    row[postcode_column] = selected_address.postcode


    def sleep(self):
        now = datetime.datetime.now
        sleeptime = None
        if self.last_openstreetmap_request_time == None:
            sleeptime = 1
        else:
            sleeptime = now - self.last_openstreetmap_request_time
        time.sleep(sleeptime)
        self.last_openstreetmap_request_time = datetime.datetime.now

    def get_column_name(self, df, column):
        return df.columns[df.columns.str.lower() == column.lower()][0]

    def get_address(self, row):
        street = row["name"]
        potential_addresses = self.address_information_collector.collect(street)
        selected_address = None
        if len(potential_addresses) == 0:
            selected_address = potential_addresses[0]
        else:
            selected_address = self.address_chooser.ask_for_address(potential_addresses)

        return selected_address