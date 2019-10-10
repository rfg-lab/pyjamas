# Equivalent to polygon analysis script_wh.

# todo later:
# - Review all plotting infrastructure.
# - Substitute prints with progress bar.

from enum import Enum, auto
import os.path
import shutil
from typing import List
import warnings

import matplotlib.pyplot as plt
import numpy
import pandas as pd
#import pylustrator
import seaborn as sns
from scipy.optimize import curve_fit

from pyjamas.pjscore import PyJAMAS
from pyjamas.rutils import RUtils


# Folder lists.
dirs_cells1: List[str] = [
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261112/annotations_cell_001.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261112/annotations_cell_002.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261112/annotations_cell_003.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261112/annotations_cell_004.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261314/annotations_cell_001.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261314/annotations_cell_002.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261314/annotations_cell_003.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/50pDMSO_11261314/annotations_cell_004.mat'
]

dirs_cells2: List[str] = [
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263031/annotations_cell_001.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263031/annotations_cell_002.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263031/annotations_cell_003.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263031/annotations_cell_004.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263233/annotations_cell_001.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263233/annotations_cell_002.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263233/annotations_cell_003.mat',
    '/Users/rodrigo/data/Images/JESSICA/CytochalasinD/20151128CytoD/5mMCytoD_11263233/annotations_cell_004.mat',
]

dirs_wounds1: List[str] = [
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130706/n3/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130708/n1/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130708/n2/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130708/n3/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130708/n4/annotations_healing.mat',
]

dirs_wounds2: List[str] = [
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130709/n1/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130709/n2/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130709/n3/annotations_healing.mat',
    '/Users/rodrigo/data/Images/WOUND_HEALING/H2OvsY27632/20130709/n6/annotations_healing.mat',
]

dirs_test1: List[str] = [
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00028.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00029.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00052.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00053.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00059.pjs'
]

dirs_test2: List[str] = [
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00060.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00061.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00065.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00068.pjs',
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00071.pjs'
]

dirs_test1_short: List[str] = [
    '/Users/rodrigo/Documents/WORK/20100803n2_488/cell_00028.pjs',
]

dirs_test2_short: List[str] = [
]

dirs_wh_1_short: List[str] = [
    '/Users/rodrigo/Documents/WORK/wound_healing/n2/annotations_healing.mat',
]

dirs_wh_2_short: List[str] = [
    '/Users/rodrigo/Documents/WORK/wound_healing/n3/annotations_healing.mat',
]

dirs_wh_gbex: List[str] = [
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100722/n1/annotations_healing.mat',  # Good myo.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100723/n1/annotations_healing.mat',  # Magnificent medial meshworks! OK myo.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100723/n2/annotations_healing.mat',  # Good myo.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100727/n2/annotations_healing.mat',  # Nice medial meshwork and cable.  % Good myo.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100803/n2/annotations_healing.mat',  # OK myo.
]

dirs_wh_late: List[str] = [
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100722/n2/annotations_healing.mat',  # OK myo (heals fast!).
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100723/n4/annotations_healing.mat',  # Nice myo, lots of macrophages underneath.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100728/n1/annotations_healing.mat',  # Good myo, macrophages underneath.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100810/n2/annotations_healing.mat',  # Good myo.
    '/Users/rodrigo/data/Images/WOUND_HEALING/20100730/n1/annotations_healing.mat',  # OK myo, macrophages underneath.
]

# Analysis parameters.
dirs1 = dirs_wh_gbex
dirs2 = dirs_wh_late

analyze_flag: bool = False  # Run analysis (results will be saved in a data file).
analysis_filename_appendix: str = '_analysis'
analysis_extension = '.csv'
save_script: bool = True  # Save the analysis script in each folder in which an analysis flag is saved.
script_filename_appendix: str = '_analysis_script'
script_extension = '.py'
intensity_flag: bool = True  # Run intensity section of the analysis/plots?
image_extension = '.tif'
# WE WILL NOT INCLUDE THIS FEATURE BELOW: I don't like the rotations of angles not multiples of 90 degrees, as they require pixel interpolation. And plus, PyJAMAS, only allows 90 degree rotations.
# black_bg: bool = False  # If the pixel value of background pixels is strictly zero, set this to one. This affects the normalization of fluorescence over time in images that have been registered and where black pixels have been introduced.

class normalization_modes(Enum):
    """
      # 0 is raw intensities; 1 normalizes for photobleaching; 2 subtracts background -image mode-, normalizes for photobleaching, and then divides each sample by its mean value over time to remove effects due to differences in expression levels.
    """
    RAW_INTENSITIES: int = auto()
    PHOTOBLEACHING: int = auto()
    BACKGROUND_PHOTOBLEACHING_MEAN: int = auto()

normalize_intensity_flag: normalization_modes = normalization_modes.BACKGROUND_PHOTOBLEACHING_MEAN
ntp: int = 308
t_res = 30  # Time resolution in seconds.
xy_res = 16/(60*1.5)  # Spatial resolution in microns.
index_time_zero = 4  # Number of time points before treatment (e.g. number of images before wounding).
t = (numpy.arange(1, ntp+1)-index_time_zero)*t_res/60.  # Time in minutes.
time_shifts = numpy.arange(-16, 17)

compile_data_flag: bool = True  # Read all data and compile into DataFrames.
plot_flag: bool = True  # Generate and display plots.
measurement_list = ['area', 'area_pctg', 'perimeter', 'perimeter_pctg', 'circularity', 'circularity_pctg',
                    'pix_vals_interior','pix_vals_interior_pctg', 'pix_vals_perimeter', 'pix_vals_perimeter_pctg',
                    'image_mean', 'image_mode', 'norm_pix_vals_interior', 'norm_pix_vals_perimeter',]
box_plot_measurements = ['area_exp_rate_constant']
column_list = ['exp_group', 'exp_idx', 'time'] + measurement_list + box_plot_measurements
group_labels = ['control', 'treatment']
ci_value = 'sd'
err_style_value = 'band'
line_width = 3

class annotation_file_extensions(Enum):
    PYJAMAS: str = '.pjs'
    SIESTA: str = '.mat'

#register_movies: bool = False  # Used for instance for neuroblasts, when no common onset is present.
#a_threshold_for_reg = 1.0  # Area threshold for registration: the first image when the polyline area is below this values is time zero.
#index_reg = ntp-8  # Index that we will call time 0 in the DataFrame (only for register_movies == True).
#if register_movies:
#    t = t - t[index_reg]  # Time is now with respect to the time point in which all movies are registered (index_reg).

brush_sz = 3  # Width of brush used to quantify polyline annotations.


if analyze_flag:
    pjs: PyJAMAS = PyJAMAS()
    pjs.brush_size = brush_sz

    cwd: str = os.getcwd()

    if intensity_flag:
        measurement_flags = None  # Measure EVERYTHING.
        image_file_path = None  # Will be loaded later.
    else:
        measurement_flags = {'area': True, 'perimeter': True, 'pixels': False, 'image': False}
        image_file_path = ''

    for folder_list in [dirs1, dirs2]:
        for ii, annotations_file in enumerate(folder_list):
            print(f"Analyzing movie {ii+1}/{len(folder_list)} ... ", end="")

            file_path, full_file_name = os.path.split(annotations_file)
            file_name, ext = os.path.splitext(full_file_name)

            # Create analysis file path.
            full_analysis_file_name = os.path.join(file_path, file_name+analysis_filename_appendix+analysis_extension)
            full_script_file_name = os.path.join(file_path,
                                                   file_name + script_filename_appendix + script_extension)

            # Figure out image file name.
            if intensity_flag:
                _, folder_name = os.path.split(file_path)
                image_file_path = os.path.join(file_path, folder_name + image_extension)
                if not os.path.exists(image_file_path):
                    image_file_path = os.path.join(file_path, folder_name + '_488' + image_extension)
                    if not os.path.exists(image_file_path):
                        image_file_path = os.path.join(file_path, folder_name + '_' + image_extension)
                        if not os.path.exists(image_file_path):
                            thefiles = [f for f in os.listdir(file_path) if f.endswith(image_extension)]
                            if len(thefiles) > 0:
                                image_file_path = os.path.join(file_path, thefiles[0])
                            else:
                                image_file_path = ''

            # Load annotation file (and image if intensity measurements are happening).
            if os.path.isfile(annotations_file) and ext == annotation_file_extensions.PYJAMAS.value:
                pjs.io.cbLoadAnnotations(annotations_file, image_file=image_file_path)
            elif os.path.isfile(annotations_file) and ext == annotation_file_extensions.SIESTA.value:
                pjs.io.cbImportSIESTAAnnotations(annotations_file, image_file=image_file_path)
            else:
                continue

            # Find indexes of first and last slice with polylines.
            first: int = 0

            for slice in pjs.polylines:
                if slice == []:
                    first += 1
                else:
                    break

            last: int = len(pjs.polylines)-1

            for slice in pjs.polylines[-1::-1]:
                if slice == []:
                    last -= 1
                else:
                    break

            # Index of last time point before treatment.
            cut_t: int = index_time_zero - first - 1
            if cut_t < 0:
                cut_t = 0

            pjs.measurements.cbMeasurePoly(first+1, last+1, measurement_flags, full_analysis_file_name)

            if save_script:
                shutil.copyfile(__file__, full_script_file_name)

            print("done!")

    #del(pjs)  # THIS DOES NOT REALLY CLOSE THE WINDOW!!!

if compile_data_flag:
    n_files_to_analyze = len(dirs1) + len(dirs2)

    # all_data is the DataFrame in which all the data will be compiled.
    # It contains one row per folder (i.e. annotation file) and time point.
    # Each row contains multiple columns with the values for different metrics in different folders and time points.
    all_data: pd.DataFrame = pd.DataFrame(numpy.nan * numpy.zeros((n_files_to_analyze*ntp, len(column_list))), columns=column_list)

    min_ind: int = 0
    max_ind: int = 0

    for ii, annotations_file in enumerate(dirs1+dirs2):
        file_path, full_file_name = os.path.split(annotations_file)
        file_name, ext = os.path.splitext(full_file_name)

        # Create analysis file path.
        full_analysis_file_name = os.path.join(file_path, file_name + analysis_filename_appendix + analysis_extension)

        msr_df = pd.read_csv(full_analysis_file_name, index_col=0)

        # Obtain the array of time points with measurements available.
        index_list = numpy.asarray(msr_df.values[0], dtype=int)

        # min_ind and max_ind delimit the rows in all_data that correspond to the time points for the current folder.
        min_ind = max_ind
        max_ind = min_ind+ntp

        # Determine both the experimental group and the experiment index within that group.
        if annotations_file in dirs1:
            all_data['exp_group'].iloc[min_ind:max_ind] = group_labels[0]
            all_data['exp_idx'].iloc[min_ind:max_ind] = dirs1.index(annotations_file)
        else:
            all_data['exp_group'].iloc[min_ind:max_ind] = group_labels[1]
            all_data['exp_idx'].iloc[min_ind:max_ind] = dirs2.index(annotations_file)

        all_data['time'].values[min_ind:max_ind] = t

        # REMEMBER: index_list is an ndarray with the relative indices to use.
        all_data['area'].values[min_ind+index_list] = numpy.asarray(msr_df.loc['area_1'])

        areas = all_data['area'].values[min_ind+index_list]
        times = all_data['time'].values[min_ind+index_list]
        max_area_ind = numpy.argmax(areas)

        with warnings.catch_warnings():
            warnings.filterwarnings('error')

            try:
                popt, pcov = curve_fit(RUtils.func_exp, times[max_area_ind:], areas[max_area_ind:],
                               p0=(areas[0], 1.0, areas[-1]))
            # If there is a Warning, do nothing.
            except Warning:
                print(f'WARNING: curve fitting error calculating rate of wound closure for {annotations_file}.')
            else:
                all_data['area_exp_rate_constant'].values[min_ind + index_list[0]] = popt[1]

        all_data['area_pctg'].values[min_ind + index_list] = 100. * numpy.asarray(msr_df.loc['area_1']) \
                                                             / numpy.mean(numpy.asarray(msr_df.loc['area_1'])[0:index_time_zero])

        all_data['perimeter'].values[min_ind+index_list] = numpy.asarray(msr_df.loc['perimeter_1'])
        all_data['perimeter_pctg'].values[min_ind + index_list] = 100. * numpy.asarray(msr_df.loc['perimeter_1']) \
                                                             / numpy.mean(numpy.asarray(msr_df.loc['perimeter_1'])[0:index_time_zero])

        all_data['circularity_pctg'].values[min_ind+index_list] = ((index_time_zero + 1) * all_data['area'].values[min_ind+index_list] / all_data['perimeter'].values[min_ind+index_list]) / numpy.mean(numpy.asarray(msr_df.loc['area_1'])[0:index_time_zero]/numpy.asarray(msr_df.loc['perimeter_1'])[0:index_time_zero])

        all_data['pix_vals_interior'].values[min_ind+index_list] = numpy.asarray(msr_df.loc['pixel_values_interior_1'])
        all_data['pix_vals_interior_pctg'].values[min_ind + index_list] = 100. * numpy.asarray(msr_df.loc['pixel_values_interior_1']) \
                                                             / numpy.mean(numpy.asarray(msr_df.loc['pixel_values_interior_1'])[0:index_time_zero])

        all_data['pix_vals_perimeter'].values[min_ind+index_list] = numpy.asarray(msr_df.loc['pixel_values_perimeter_1'])
        all_data['pix_vals_perimeter_pctg'].values[min_ind + index_list] = 100. * numpy.asarray(msr_df.loc['pixel_values_perimeter_1']) \
                                                             / numpy.mean(numpy.asarray(msr_df.loc['pixel_values_perimeter_1'])[0:index_time_zero])

        all_data['image_mean'].values[min_ind+index_list] = numpy.asarray(msr_df.loc['image_mean'])
        all_data['image_mode'].values[min_ind+index_list] = numpy.asarray(msr_df.loc['image_mode'])

    all_data['circularity'] = 4 * numpy.pi * all_data['area'].values / numpy.square(all_data['perimeter'].values)

    #todo: normalized measurements, wound area rate exponential fitting + rate calculation.

    if normalize_intensity_flag == normalization_modes.RAW_INTENSITIES:
        all_data['norm_pix_vals_interior'] = all_data['pix_vals_interior'].values
        all_data['norm_pix_vals_perimeter'] = all_data['pix_vals_perimeter'].values

    elif normalize_intensity_flag == normalization_modes.PHOTOBLEACHING:
        all_data['norm_pix_vals_interior'] = all_data['pix_vals_interior'].values / all_data['image_mean'].values
        all_data['norm_pix_vals_perimeter'] = all_data['pix_vals_perimeter'] / all_data['image_mean'].values

    elif normalize_intensity_flag == normalization_modes.BACKGROUND_PHOTOBLEACHING_MEAN:
        all_data['norm_pix_vals_interior'] = (all_data['pix_vals_interior'].values - all_data['image_mode'].values) / all_data['image_mean'].values
        all_data['norm_pix_vals_perimeter'] = (all_data['pix_vals_perimeter'] - all_data['image_mode'].values) / all_data['image_mean'].values


    if plot_flag:
        sns.set()
        sns.set_style("white")

        # Mean plots comparing two groups.
        # todo: outward pointing ticks, axes units, exponential fits of the data as violin plots or box plots.
        for a_measurement in measurement_list:
            plt.figure()
            ax = sns.lineplot(x='time', y=a_measurement, hue='exp_group', data=all_data, ci=ci_value, err_style=err_style_value, lw=line_width, legend=None)
            ax.set_ylim([min(ax.dataLim.ymin-.05*ax.dataLim.ymin, 0), ax.dataLim.ymax+.05*ax.dataLim.ymax])

            sns.despine()
            plt.show()

        # Plot individual curves for each of the folders.
        # use data=all_data.query("exp_group=='treatment'") to plot only the treatment group (for example).
        for a_measurement in measurement_list:
            plt.figure()
            ax = sns.lineplot(x='time', y=a_measurement, hue='exp_group', data=all_data, estimator=None, units='exp_idx', lw=line_width, legend=None)
            ax.set_ylim([min(ax.dataLim.ymin-.05*ax.dataLim.ymin, 0), ax.dataLim.ymax+.05*ax.dataLim.ymax])

            sns.despine()
            plt.show()

        # Box plots for metrics that summarize experiments with a number each (eg. area rate constant).
        for a_measurement in box_plot_measurements:
            plt.figure()
            sns.boxplot(x='exp_group', y=a_measurement, data=all_data)
            sns.swarmplot(x='exp_group', y=a_measurement, data=all_data, color="black")

            sns.despine()
            plt.show()

def func_exp(x: numpy.ndarray, a: float, b: float, c: float) -> numpy.ndarray:
    return a * numpy.exp(-b * x) + c
