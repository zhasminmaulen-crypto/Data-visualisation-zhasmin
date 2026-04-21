function drawGraphs(data) {

    const keys = Object.keys(data.correlation);

    let matrix = [];

    for (let i = 0; i < keys.length; i++) {
        let row = [];
        for (let j = 0; j < keys.length; j++) {
            row.push(data.correlation[keys[i]][keys[j]]);
        }
        matrix.push(row);
    }

    Plotly.newPlot("heat", [{
        z: matrix,
        x: keys,
        y: keys,
        type: "heatmap"
    }]);

    let firstKey = Object.keys(data.histograms)[0];

    Plotly.newPlot("hist", [{
        x: data.histograms[firstKey],
        type: "histogram"
    }]);
}