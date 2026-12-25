# 32 unsynthesised natural still lifes
(as of 25 December 2026)
## Prerequisites
* Python (preferably 3.10 or later)
* Lifelib (install with ``python -m pip install --upgrade python-lifelib``)
* 7zip (optional, but what ended up being used to compress the component lines)
## DECOMPRESS BEFORE RUNNING!!
``componentlines.sjk.gz`` is a rather unwieldy file, totaling over 520,000 lines when uncompressed, hence why you'll need to decompress it first (as ``minjuku.py`` won't take it very nicely otherwise).
Lots of tools exist to decompress gzip files, so what tool you choose to use is entirely at your discretion (in 7zip, the resulting file can be extracted and the original file returned to its proper location), although extraction of the archive is easily achievable in Windows.
## Running the proof
At the moment, ``minjuku.py`` is preconfigured to generate the list of unsynthesised still lifes whilst printing all component lines that are necessary for the proof, without any extra arguments - ``python minjuku.py`` creates a file named "proof.txt" with the 32 unsynthesised still lifes.
Piping the lines output by the program to a file allows you to inspect and verify the syntheses after the fact, like so:``python minjuku.py > componentlines_alt.sjk``. This precludes the filling of your console with unparseable data (to the human eye, at least.) The resulting file is the absolute *minimum* of all that is necessary for the proof, which might make a few lines shorter than the component data that comes packaged (assuming you add other components, as the prepackaged version has already been optimized.)
### Verification
The ``checkfile`` function can be used any known to  determine the validity of *all* of the known components - to achieve this, modify the function inside ``minjuku.py`` with the name of the file in question. Checking each line for validity is a lot more computationally expensive than simply finding a synthesis for each still life using known component lines, which is why it usually takes *much* longer to finish! The components have already been checked beforehand, so as to not spoil any obtainable results, but they may be checked again if you wish to do so. 
## The current list
```
xs25_31e808ogkczw359a6
xs25_cila84koz06a953
xs26_0ca9eg8oz69bq23
xs26_0ca9lmz699r443
xs26_0mll2zo9go3qic
xs27_2llm86picz012453
xs27_8kic0ciarzx359a6
xs27_ml5a4oz1248c1d96
xs28_031km92sgz6a870643
xs28_0md1u08u156z122611
xs28_4a9bq2koz255d443
xs28_64k69riiczw11x6513
xs28_8u1j8bbgz34a9611
xs28_g8eh5m88gz121ei871
xs29_35s2koz259c5iq23
xs29_g88b9m44oz122bkl91
xs30_0ggm9jqik8z12430eio
xs30_0j96o6icz1qa2t5zw11
xs30_354kb9aczxdd0e913
xs30_ci6k9bo8a6zw11x23156
xs30_g88cimgu156z123c96
xs30_g88mlhe8gz121eia611
xs31_g886ll2zdlhjk9zx66
xs31_2530f9a4zxgbhd59a4zy01
xs31_39eg6t1eoz0178a511
xs32_0ca9b871zra1t552z011
xs32_39egmi4oz699607853
xs32_69bqa4ogka4zwmk452zw11
xs32_ca9lmz354no3qic
xs32_caaj2ac0s4ozw17897011
xs32_ciabaicz8kiricz066
xs32_xmll2z8eh6o5d96zw121
```
