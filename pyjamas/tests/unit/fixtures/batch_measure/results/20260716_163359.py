import marimo

__generated_with = "0.14.17"
app = marimo.App(width="full")


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        # PyJAMAS notebook 20260716_163359
        """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## Setup

        We start by importing the packages necessary to run and plot the analysis. We also create lists that define what we will be plotting.
        """
    )
    return


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import plotly.express as px
    import sys
    sys.path.extend(['/Users/rodrigo/src/pyjamas_dev'])
    from pyjamas.rutils import RUtils

    return RUtils, mo, pd, px


@app.cell
def _():
    METRICS = [{'y_feature': 'area (μm²)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'perimeter (μm)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'circularity (dimensionless)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'raw pixel values interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'raw pixel values perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'image mean', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'image mode', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'normalized pixel values interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'normalized pixel values perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'std interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'std perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'normalized std interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'normalized std perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'heterogeneity interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'heterogeneity perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'total normalized pixel values interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'total normalized pixel values perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'scaled normalized pixel values interior', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'scaled normalized pixel values perimeter', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'area (%)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'perimeter (%)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'circularity (%)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'raw pixel values interior (%)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'raw pixel values perimeter (%)', 'x_feature': 'time (min)', 'kind': 'time', 'err_feature': 'sem'}, {'y_feature': 'closure rate constant - area (1/min)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'closure rate constant - perimeter (1/min)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'area (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'perimeter (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'circularity (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'normalized pixel values interior (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'normalized pixel values perimeter (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'total normalized pixel values interior (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'total normalized pixel values perimeter (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'heterogeneity interior (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}, {'y_feature': 'heterogeneity perimeter (% change)', 'x_feature': None, 'kind': 'box', 'err_feature': None}]
    PLOT_STYLE = 'box'  # self.plot_style_value
    ERR_STYLE = 'band' # self.err_style_value
    return ERR_STYLE, METRICS, PLOT_STYLE


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        Run the analysis (uncomment the code in this cell; otherwise see below to load analysis results from disk):
        """
    )
    return


@app.cell
def _(RUN_ANALYSIS_CODE):
    # import sys
# sys.path.extend(['/Users/rodrigo/src/pyjamas_dev'])
# from pyjamas.pjscore import PyJAMAS

# a = PyJAMAS()

# parameters = {'folders': ['/Users/rodrigo/src/pyjamas_dev/pyjamas/tests/unit/fixtures/batch_measure/water_1', '/Users/rodrigo/src/pyjamas_dev/pyjamas/tests/unit/fixtures/batch_measure/water_2', '/Users/rodrigo/src/pyjamas_dev/pyjamas/tests/unit/fixtures/batch_measure/juice'], 'analyze_flag': True, 'analysis_filename_appendix': '_analysis', 'analysis_extension': '.csv', 'save_results': True, 'script_filename_appendix': '_analysis_script.ipynb', 'results_folder': '/Users/rodrigo/src/pyjamas_dev/pyjamas/tests/tmp/batch_measure/results', 'intensity_flag': True, 'image_extension': '.tif', 'normalize_intensity_flag': 3, 't_res': 30.0, 'xy_res': 0.178, 'index_time_zero': 2, 'plot_flag': False, 'names': ['water 1', 'water 2', 'juice'], 'err_style_value': 'band', 'plot_style_value': 'box', 'brush_sz': 3}

# a.batch.cbMeasureBatch(parameters)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        Or load analysis results from disk:
        """
    )
    return


@app.cell
def _(pd):
    all_data = pd.read_csv('/Users/rodrigo/src/pyjamas_dev/pyjamas/tests/tmp/batch_measure/results/20260716_163359_analysis.csv')
    return (all_data,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        Plot results: first, set up plots.
        """
    )
    return


@app.cell
def _(all_data, px):
    group_labels = all_data['experimental group'].unique()
    n_groups: int = len(group_labels)
    a_color_scale = px.colors.qualitative.D3[:n_groups]
    alpha = 0.6
    return a_color_scale, alpha, group_labels


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## Plots
        
        You may use *fig.write_image("filename.ext")* after the code that creates figure *fig* to save the figure. *ext* can be png, svg, etc ... 
        
        For information on how to edit figure properties, take a look at the documentation for the [PyJAMAS plotting API](https://pyjamas.readthedocs.io/manual/measuring.html#measurement-output-interactive-notebooks) or at the [plotly API](https://plotly.com/python/reference/).
        """
    )
    return


@app.cell
def _(METRICS, mo):
    kinds = sorted({m['kind'] for m in METRICS}, reverse=True)
    kind = mo.ui.dropdown(options=kinds, value=kinds[0], label="metric type")
    return (kind,)


@app.cell
def _(METRICS, kind, mo):
    metric_options = [m['y_feature'] for m in METRICS if m['kind'] == kind.value]
    metric = mo.ui.dropdown(options=metric_options, value=metric_options[0] if metric_options else None, label="metric",
    )
    return (metric,)


@app.cell
def _(PLOT_STYLE, kind, mo):
    if kind.value == "box":
        plot_options = ["box", "strip", "violin"]
        default_plot = PLOT_STYLE if PLOT_STYLE in plot_options else "box"
    else:
        plot_options = ["mean", "individual"]
        default_plot = "mean"

    plot_mode = mo.ui.dropdown(options=plot_options, value=default_plot, label="plot")
    return (plot_mode,)


@app.cell
def _(ERR_STYLE, plot_mode, mo):
    if plot_mode.value == "mean":
        err_options = ["band", "bars"]
        default_err = ERR_STYLE if ERR_STYLE in err_options else None
    else:
        err_options = []
        default_err = None

    err_style = mo.ui.dropdown(options=err_options, value=default_err, label="error style")
    return (err_style,)


@app.cell
def _(
        METRICS,
        RUtils,
        a_color_scale,
        all_data,
        alpha,
        err_style,
        group_labels,
        kind,
        metric,
        plot_mode,
        px,
):
    themetric = next(
        (
            m for m in METRICS
            if m['kind'] == kind.value and m['y_feature'] == metric.value
        ),
        None,
    )

    if themetric is None:
        fig = None
        group_figs = []
    else:
        x_feature = themetric.get('x_feature', kind.value)
        y_feature = themetric.get('y_feature', metric.value)
        layout_kwargs = themetric.get('layout_kwargs', {})
        trace_kwargs = themetric.get('trace_kwargs', {})
        mode = plot_mode.value

        if mode == 'mean':
            fig = RUtils.plotly_lineplot_witherrors(
                all_data,
                x_feature=x_feature,
                y_feature=y_feature,
                err_feature='sem',
                hex_palette=a_color_scale,
                err_style=err_style.value,
                alpha=alpha,
            )
            RUtils.plotly_format_figure(fig, y_range=(0, None), x_label=x_feature, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)
            group_figs = []

        elif mode == 'individual':
            fig = px.line(
                all_data,
                x=x_feature,
                y=y_feature,
                color='experimental group',
                line_group = 'file name',
                hover_data=['file name'],
                labels={'experimental group': 'group'},
                template='simple_white',
            )
            fig.update_traces(line=dict(width=3))
            RUtils.plotly_format_figure(fig, x_label=x_feature, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)

            group_figs = []
            for grp in group_labels:
                gfig = px.line(
                    all_data[all_data['experimental group'] == grp],
                    x=x_feature,
                    y=y_feature,
                    color='experiment index',
                    hover_data=['file name'],
                    labels={'experiment index': 'index'},
                    template='simple_white',
                )
                gfig.update_traces(line=dict(width=3))
                RUtils.plotly_format_figure(gfig, y_range=(0, None), x_label=x_feature, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)
                group_figs.append(gfig)

        else:
            fig = RUtils.plotly_boxplot(
                all_data,
                hex_palette=a_color_scale,
                y_feature=y_feature,
                plot_style=plot_mode.value,
            )
            RUtils.plotly_format_figure(fig, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)
            group_figs = []

    return fig, group_figs


@app.cell
def _(err_style, fig, group_figs, kind, metric, mo, plot_mode):
    controls = mo.hstack([kind, metric, plot_mode, err_style], justify="start", gap=1)

    if plot_mode.value == "individual":
        individual_panel = mo.vstack(group_figs)
        fig_panel = mo.vstack([fig, individual_panel])
    else:
        fig_panel = fig

    mo.vstack([controls, fig_panel])
    return


if __name__ == "__main__":
    app.run()
