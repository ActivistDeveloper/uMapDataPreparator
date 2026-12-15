# uMapDataPreparator

## Purpose
Umap(https://umap.openstreetmap.de/) is a service for creating specialized maps and enriching them with additional information.
One way to enrich a map with additional information is to add markers to the map, which can carry some data.
There are different ways to add these markers to the map:
1. Add the markers manually via the Umap-UI
2. Import data from a file
3. Linked to a file from an external source

The scripts in this repository shall assist in assembling data for tasks 2 and 3.
The script [ParseCSVToGeoJSON](#ParseCSVToGeoJSON) covers taks 2 and script [FillCSVLongitudeLatitudeGaps](#FillCSVLongitudeLatitudeGaps) implements task 3.

### Preperation
Both scripts need the following additional packagages for execution:
- pandas
- requests

Install them (preferably in a [virtual environment](https://docs.python.org/3/library/venv.html)) before executing one of the scripts.

### Usage

#### ParseCSVToGeoJSON

For exectuting the script ParseCSVToGeoJSON run it via the following command:

```
python3 ParseCSVToGeoJSON.py
```

##### Parameters

###### InputFile
You can specify an input file, which data shall be parsed by adding option -i when running the script.
If you run the script without specifying the input file it expects to find a file called "Neue-Heimstaden-Häuser-für-die-Karte.csv" at the same location as the script.

####### Neue-Heimstaden-Häuser-für-die-Karte.csv
The previously mentioned file at this or another given location is expected to  be a .csv where the first row has the following structure:

|name|Bezirk|Stadtteil|Milieuschutzgebiet|Objektnummer|Abgeschlossenheitsbescheinigung|Abwendungsvereinbarung|Kaufdatum|Vorbesitzer_in|Umwandlungserlaubnis|Wohnungseinheiten|Gewerbeeinheiten|Kaufdatum Akelius|Unterfirma|Notizen|Layer|
|----|------|---------|-------------------|------------|-------------------------------|----------------------|---------|-------------|--------------------|---------|----------------|-----------------|----------|-------|-----| 

For now only these rows will be processed, where the value of column Layer is "ohne Akelius"

####### OutputFile
You can also specify an OutputFile by using paramter -o. The parsed geoson data will be stored in this file. If you don not specify an output parameter the parsed data will only be printed to the terminal but not stored in a file.

#### FillCSVLongitudeLatitudeGaps

For executing the script FillCSVLongitudeLatitudeGaps run it via the following command:

```
python3 FillCSVLongitudeLatitudeGaps.py -i <InputFile>
```

##### Parameters
When executing the script [FillCSVLongitudeLatitudeGaps](#FillCSVLongitudeLatitudeGaps) you must specify an [InputFile](#InputFile) and can specify an [OutputFile](#outputfile).

###### InputFile
Specifying an <InputFile> via prefix -i|--input_file_path is mandatory. It is expected to be a csv file with at least the columns name, longitude and latitude, stadtteil, bezirk and plz. The value in column name shall specify a street and a number, which will be used to determine the matching location (longitude and latitude). If longitude and latitude in a row of the csv is missing the script will fill these data gaps.

###### OutputFile
You can also specify an OutputFile via prefix -o|--output_file_path. Specifying a path for the output file is optional. If no output path is specified the changes will be written back to the file which is specified as <InputFile>.