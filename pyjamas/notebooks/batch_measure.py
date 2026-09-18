import marimo

__generated_with = "0.14.17"
app = marimo.App(width="full")


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        # PyJAMAS notebook {{DATE_TIME}}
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
    sys.path.extend(['{{PJS_PATH}}'])
    from pyjamas.pjscore import PyJAMAS
    from pyjamas.rutils import RUtils

    return PyJAMAS, RUtils, mo, pd, px


@app.cell
def _():
    METRICS = {{METRICS}}
    PLOT_STYLE = '{{PLOT_STYLE}}'  # self.plot_style_value
    ERR_STYLE = '{{ERR_STYLE}}' # self.err_style_value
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
    {{RUN_ANALYSIS_CODE}}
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
    all_data = pd.read_csv('{{CSV_FILE_PATH}}')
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

        You may use *fig_plots.write_image("filename.ext")* after the code that creates figure *fig_plots* to save the figure. *ext* can be png, svg, etc ... 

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
def _(ERR_STYLE, mo, plot_mode):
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
        fig_plots = None
        group_figs = []
    else:
        x_feature = themetric.get('x_feature', kind.value)
        y_feature = themetric.get('y_feature', metric.value)
        layout_kwargs = themetric.get('layout_kwargs', {})
        trace_kwargs = themetric.get('trace_kwargs', {})
        mode = plot_mode.value

        if mode == 'mean':
            fig_plots = RUtils.plotly_lineplot_witherrors(
                all_data,
                x_feature=x_feature,
                y_feature=y_feature,
                err_feature='sem',
                hex_palette=a_color_scale,
                err_style=err_style.value,
                alpha=alpha,
            )
            RUtils.plotly_format_figure(fig_plots, y_range=(0, None), x_label=x_feature, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)
            group_figs = []

        elif mode == 'individual':
            fig_plots = px.line(
                all_data,
                x=x_feature,
                y=y_feature,
                color='experimental group',
                line_group = 'file name',
                hover_data=['file name'],
                labels={'experimental group': 'group'},
                template='simple_white',
                render_mode = 'svg',
            )
            fig_plots.update_traces(line=dict(width=3))
            RUtils.plotly_format_figure(fig_plots, x_label=x_feature, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)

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
                    render_mode='svg',
                )
                gfig.update_traces(line=dict(width=3))
                RUtils.plotly_format_figure(gfig, y_range=(0, None), x_label=x_feature, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)
                group_figs.append(gfig)

        else:
            fig_plots = RUtils.plotly_boxplot(
                all_data,
                hex_palette=a_color_scale,
                y_feature=y_feature,
                plot_style=plot_mode.value,
            )
            RUtils.plotly_format_figure(fig_plots, y_label=y_feature, layout_kwargs=layout_kwargs, trace_kwargs=trace_kwargs)
            group_figs = []

    return fig_plots, group_figs


@app.cell
def _(err_style, fig_plots, group_figs, kind, metric, mo, plot_mode):
    controls = mo.hstack([kind, metric, plot_mode, err_style], justify="start", gap=1)

    if plot_mode.value == "individual":
        individual_panel = mo.vstack(group_figs)
        fig_panel = mo.vstack([fig_plots, individual_panel])
    else:
        fig_panel = fig_plots

    mo.vstack([controls, fig_panel])
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
        ## Trajectories

        You may use *fig_trajectories.write_image("filename.ext")* after the code that creates figure *fig_trajectories* to save the figure. *ext* can be png, svg, etc ... 

        For information on how to edit figure properties, take a look at the documentation for the [PyJAMAS plotting API](https://pyjamas.readthedocs.io/manual/measuring.html#measurement-output-interactive-notebooks) or at the [plotly API](https://plotly.com/python/reference/).
        """
    )
    return


@app.cell
def _(T_RES, XY_RES):
    xy_res = {{XY_RES}}
    t_res = {{T_RES}}
    return t_res, xy_res


@app.cell
def _(all_data, mo):
    unique = all_data[['experimental group', 'experiment index', 'file name']].drop_duplicates()
    sample_strings = (unique['experimental group'] + ', ' + unique['experiment index'].astype(int).astype(str) + ': ' + unique['file name']).tolist()

    sample_dropdown = mo.ui.dropdown(options=sample_strings, value=sample_strings[0], label="sample")

    colourby_options = ["trajectory", "time"]
    colourby_dropdown = mo.ui.dropdown(options=colourby_options, value=colourby_options[0], label='colour by:')

    return colourby_dropdown, sample_dropdown


@app.cell
def _(PyJAMAS, RUtils, colourby_dropdown, mo, sample_dropdown, t_res, xy_res):
    fig_trajectories = None
    apjs = PyJAMAS()

    thepath = sample_dropdown.value.split(":", 1)[1].strip()  # keep only the file path part
    if not thepath.endswith("_analysis.csv"):
        raise ValueError(f"Expected path ending in '_analysis.csv', got: {thepath}")
    thepath = thepath[:-len("_analysis.csv")] + ".pjs"

    apjs.io.cbLoadAnnotations([thepath], '')

    if not any(apjs.fiducials):
        apjs.image.cbCentroidSeeds(1, apjs.n_frames, wait_for_thread=True)

    fig_trajectories = RUtils.plotly_trajectories(apjs.fiducials, xy_res, t_res, colourby_dropdown.value)

    mo.vstack([mo.hstack([sample_dropdown, colourby_dropdown]), fig_trajectories])
    return


if __name__ == "__main__":
    app.run()
