// 页面加载完成后的简单交互效果
window.addEventListener('DOMContentLoaded', function () {
    const cards = document.querySelectorAll('.movie-card, .about-card, .stat-card');
    cards.forEach(function (card, index) {
        card.style.opacity = '0';
        card.style.transform = 'translateY(12px)';
        setTimeout(function () {
            card.style.transition = '0.45s ease';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 45);
    });
});
