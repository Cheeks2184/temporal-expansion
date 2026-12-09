# Independent input audit of the DES calibration realizations

GPT-6 Luna xhigh, registered baseline 2095833. Read-only inventory of 11 files at DES-SN5YR commit c9a4fcafc4cbd19bd750dee47fc76194a45c181f via the GitHub connector. The exact path, size and Git blob identifiers returned by the worker are recorded in the [manifest](../../data/debass-calibration-products.json).

The ten DOV0UNC–DOV9UNC INFO files each contain 44 MAGSHIFT and 44 WAVESHIFT inputs. The schemas match across realizations and include the DES g,r,i,z bands. These inputs define perturbations to the filter calibration and effective wavelengths used to build the surfaces. They supply no event-level distance responses.

In contrast, the pinned 7_PIPPIN_FILES/base_files/lcfit/fitopts.yml gives nine cal_1 through cal_9 options with 0.3 entries referencing SALT3.DES5YR-SYS/SALT3.MODEL001 through 009. The file also defines MWEBV, CALSPEC, redshift and COLORLAW settings. It does not map the ten Dovekie inputs to either survey's fitted distance responses. Source retrieval and schema/value parsing passed for all 11 authorized paths. No science score or fit was computed.
