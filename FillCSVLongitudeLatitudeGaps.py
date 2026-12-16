import argparse
import pandas as pd
from Helper.CSVGapFiller import CSVGapFiller

pd.options.display.precision = 6


if __name__ == "__main__":

    parser = argparse.ArgumentParser(prog="uMapDataPreparator")
    parser.add_argument("-i", "--input_file_path", type=str)
    parser.add_argument("-o", "--output_file_path", type=str)

    args = parser.parse_args()

    input_filepath = args.input_file_path

    try:
        if input_filepath:
            df = pd.read_csv(input_filepath, dtype=str, keep_default_na=False)

            filler = CSVGapFiller(df)
            filler.fill()

            if not args.output_file_path:
                output_file_path = args.input_file_path
            df.to_csv(output_file_path, index = False)
        else:
            print("You did not specify an input file. Please specify " \
            "an input file by using parameters -i or --input_file_path " \
            "when executing FillCSVLongitudeLatitudeGaps.py")        
    except FileNotFoundError:
        print("Could not load file from location: " + args.input_file_path)
    except:
        print("Ups, something went wrong!")

