# 73 unsynthesised natural still lifes
(as of 2 December 2026)
## Prerequisites
* Python (preferably 3.10 or later)
* Lifelib (install with ``python -m pip install --upgrade python-lifelib``)
* 7zip (optional, but what ended up being used to compress the component lines)
## DECOMPRESS BEFORE RUNNING!!
``componentlines.sjk.gz`` is a rather unwieldy file, totalling over 520,419 lines, hence why you'll need to decompress it first (as ``minjuku.py`` won't take it very nicely otherwise).
Lots of tools exist to decompress gzip files, so what tool you choose to use is entirely at your discretion (in 7zip, the resulting file can be extracted and the original file returned to its proper location.)
## Running the proof
At the moment, ``minjuku.py`` is preconfigured to generate the list of unsynthesised still lifes without returning any component lines, without any extra arguments - ``python minjuku.py`` creates a file named "proof.txt" with the 73 unsynthesised still lifes; this is useful if you've already checked each component line for validity, but slightly unsettling otherwise.
Piping the lines output by the program allows you to inspect and verify the syntheses after the fact, like so:``python minjuku.py > componentlines_alt.sjk``. This precludes the filling of your console with unparseable data (to the human eye, at least.)
### Verification
The ``checkfile`` function can be used any known to  determine the validity of *all* of the known components - to achieve this, modify the function inside ``minjuku.py`` with the name of the file in question. Checking each line for validity is a lot more computationally expensive than simply finding a synthesis for each still life using known component lines, which is why it usually takes *much* longer to finish!
## The current list
```
xs25_ml5a4oz1107a871
xs25_31e808ogkczw359a6
xs25_cila84koz06a953
xs26_0ca9eg8oz69bq23
xs26_0ca9lmz699r443
xs26_0gil5a8cz345chr
xs26_0mlhik8a6z12268d
xs26_0mll2zo9go3qic
xs27_qd1e8gzo4pbipz01
xs27_0g88brz34baqaa6
xs27_2llm86picz012453
xs27_8kic0ciarzx359a6
xs27_8kk69ngciczx35421
xs27_ciab9aczmk453z11
xs27_ml5a4oz1248c1d96
xs27_mm0mp2sgz122c543
xs28_69n8b9mkiczx1243
xs28_031km92sgz6a870643
xs28_0md1u08u156z122611
xs28_255q8id96z69a521
xs28_31e80g9fgkczw330343
xs28_4a9bq2koz255d443
xs28_64k69riiczw11x6513
xs28_8u1j8bbgz34a9611
xs28_g88m9a4o0ooz0125aa43
xs28_g8eh5m88gz121ei871
xs29_069di8cik8zcie0343
xs29_069di8cik8zoie0343
xs29_2lm0e996z345d853
xs29_35s2koz259c5iq23
xs29_cko0uhjob96zx346
xs29_g88b9m44oz122bkl91
xs29_g88m952z122ro3qic
xs29_g8ehrgn96z178a6
xs30_g88mlhe8gz121eio1221
xs30_0g8ehlmz3egje0346
xs30_0ggm9jqik8z12430eio
xs30_0j96o6icz1qa2t5zw11
xs30_2lm88gz3egnc1d96
xs30_31e8g0s4oa52zc871w321
xs30_354kb9aczxdd0e913
xs30_358mhfgc4ozx69c321
xs30_69bqik8zciim4k8zx11
xs30_ca23qicz359f0cko
xs30_ci6k9bo8a6zw11x23156
xs30_g88cimgu156z123c96
xs30_g88m5l68oz122dkl91
xs30_g88mlhe8gz121eia611
xs31_g886ll2zdlhjk9zx66
xs31_g8ieg62s53z123clp1
xs31_0g88bbgzol58e1diic
xs31_0kc0si96zo97oi6z643
xs31_2530f9a4zxgbhd59a4zy01
xs31_39eg6t1eoz0178a511
xs31_699eg6t1eozx35871
xs31_g88m44m453z122dlld
xs31_wciqb96zciqiicz066
xs32_8e1dqz35s1u2qrzx1
xs32_g84q2riiczd55dia4
xs32_0ca9b871zra1t552z011
xs32_39egmi4oz699607853
xs32_4a9mge2oc2qcz0643x1221
xs32_699m4kozmlla22acz1
xs32_69bqa4ogka4zwmk452zw11
xs32_ca9lmz354no3qic
xs32_caaj2ac0s4ozw17897011
xs32_ci6o6p5izw110785d96
xs32_ciabaicz8kiricz066
xs32_g886l5a8ozdlh95d11
xs32_g88m952z123cikmkia4zy21
xs32_xmll2z8eh6o5d96zw121
xs33_0j5c487p46z349d1dd
xs34_br0raiczbmgmkiczx1
```
