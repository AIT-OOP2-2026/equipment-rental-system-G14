// 学年別利用回数グラフ（棒グラフ）
// templates/charts/grade_chart.html の #grade-chart-data からデータを受け取って描画する
(function () {
    const CHART_JS_URL = 'https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js';

    function drawGradeChart() {
        const canvas = document.getElementById('grade-chart');
        const dataElement = document.getElementById('grade-chart-data');
        if (!canvas || !dataElement) return;

        const stats = JSON.parse(dataElement.textContent);

        new Chart(canvas, {
            type: 'bar',
            data: {
                labels: stats.labels,              // ['1年', '2年', '3年', '4年']
                datasets: [{
                    label: '利用回数',
                    data: stats.counts,
                    backgroundColor: 'rgba(54, 162, 235, 0.6)',
                    borderColor: 'rgba(54, 162, 235, 1)',
                    borderWidth: 1
                }]
            },
            options: {
                plugins: {
                    legend: { display: false },
                    tooltip: {
                        callbacks: {
                            label: (context) => context.parsed.y + '回'
                        }
                    }
                },
                scales: {
                    x: { title: { display: true, text: '学年' } },
                    y: {
                        beginAtZero: true,
                        ticks: { precision: 0 },   // 回数なので整数だけ表示
                        title: { display: true, text: '利用回数（回）' }
                    }
                }
            }
        });
    }

    // Chart.js がまだ読み込まれていなければ読み込んでから描画する
    if (window.Chart) {
        drawGradeChart();
    } else {
        const script = document.createElement('script');
        script.src = CHART_JS_URL;
        script.onload = drawGradeChart;
        document.head.appendChild(script);
    }
})();