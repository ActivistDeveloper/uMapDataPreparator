import argparse
from Helper.AddressChooser import AddressChooser
from Helper.InputData import InputData
from Helper.FeaturePopulator import FeaturePopuplator
from Objects.FeatureCollection import FeatureCollection

def populate(unpopulated_features):

    address_chooser = AddressChooser()
    for unpopulated_feature in unpopulated_features:
        print ("Possible options for: " + str(unpopulated_feature.feature.toJSON()))
        address_options = unpopulated_feature.possible_options
        
        selected_address = address_chooser.ask_for_address(address_options)

        unpopulated_feature.feature.populate(selected_address)

if __name__ == "__main__":

    parser = argparse.ArgumentParser(prog="uMapDataPreparator")
    parser.add_argument("-i", "--input_file_path", default="Neue-Heimstaden-Häuser-für-die-Karte.csv", type=str)
    parser.add_argument("-o", "--output_file_path", type=str)

    args = parser.parse_args()

    try:
        # Feature data from csv
        input_data_reader = InputData(args.input_file_path)
        features = input_data_reader.get_features_without_akelius()

        feature_populator = FeaturePopuplator(features)
        feature_populator.populate()

        print("Unpopulated features: ")

        unpopulatable_features = feature_populator.get_unpopulated_features()
        populate(unpopulatable_features)

        feature_collection = FeatureCollection(features)

        print("Feature Collection: ")
        print(feature_collection.toJSON())

        if (args.output_file_path != None):
            with open(args.output_file_path, "w", encoding="utf-8") as f:
                f.write(feature_collection.toJSON())
                
    except FileNotFoundError:
        print("Could not load file from location: " + args.input_file_path)
    except:
        print("Ups, something went wrong!")

    
    