
const monthlyCanvas =
    document.getElementById("monthlyChart");

const monthlyData = JSON.parse(
    document.getElementById("monthlyChartData").textContent
);

if (monthlyData.labels.length === 0) {
    // 貸出データがない場合
    monthlyCanvas.hidden = true;

    document.getElementById(
        "monthlyChartEmpty"
    ).hidden = false;

} else {
    // グラフの描画
    new Chart(monthlyCanvas, {
        type: "bar",

        data: {
            labels: monthlyData.labels,

            datasets: [{
                label: "貸出件数",
                data: monthlyData.counts,
                backgroundColor: "rgba(54, 162, 235, 0.6)",
                borderColor: "rgb(54, 162, 235)",
                borderWidth: 1
            }]
        },

        options: {
            responsive: true,

            scales: {
                x: {
                    title: {
                        display: true,
                        text: "年月"
                    }
                },

                y: {
                    beginAtZero: true,

                    title: {
                        display: true,
                        text: "貸出件数"
                    },

                    ticks: {
                        precision: 0
                    }
                }
            }
        }
    });
}
