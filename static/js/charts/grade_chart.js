// 学年別利用回数グラフ（棒グラフ）
// templates/charts/grade_chart.html の #grade-chart-data からデータを受け取って描画する
// ※ Chart.js 本体はトップページ（index.html）で読み込み済みであることを前提とする
(function () {
    const canvas = document.getElementById('grade-chart');
    const dataElement = document.getElementById('grade-chart-data');
    if (!canvas || !dataElement) return;

    if (typeof Chart === 'undefined') {
        console.error('Chart.js が読み込まれていないため、学年別利用回数グラフを表示できません。');
        return;
    }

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
})();