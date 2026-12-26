/* Auto-synced from https://huangguotv.github.io/publish.js (SPEED_LINES) */
var subdomains = [
    'dvel8i',
    'xdrnn',
    'ey7e',
    'ujyw',
    'thu',
    'pku',
    'fdu',
    'hit'
];
function getRandomSubdomain(availableSubdomains) {
    var index = Math.floor(Math.random() * availableSubdomains.length);
    return availableSubdomains.splice(index, 1)[0];
}
function getRandomString() {
    var result = '';
    var characters = 'abcdefghijklmnopqrstuvwxyz';
    for (var i = 0; i < 3; i++) result += characters.charAt(Math.floor(Math.random() * characters.length));
    return result;
}
var emails = [
    'huangguoaiai@gmail.com'
];
var urls = [
    'cauwveawp.cc/',
    'urmzmurai.cc/'
];
var JumpPage = "";
var newestUrls = [];
var availableSubdomains = subdomains.slice();
for (var i = 0; i < urls.length * 3; i++) {
    newestUrls.push('https://' + getRandomSubdomain(availableSubdomains) + '.' + urls[i % urls.length]);
}
var otherUrls = [
    'https://y03110619.github.io/',
    'https://huangguotv.github.io/',
];
var highSpeedUrls = [
    'https://d2f1636icqru0f.cloudfront.net/'
];
var foreverUrls = [
    'https://y03110619.github.io/',
    'https://huangguotv.github.io/',
];
var notices = [
    '* 本页由官方 GitHub 发布页 SPEED_LINES 自动同步，请勿修改。',
    '* 线路不可用时请等待 30 分钟自动更新，或打开官方发布页核对。',
];
function createFieldElem(option) {
    var fieldElem = document.createElement('div');
    fieldElem.setAttribute('class', ['field', option.classStr].join(' '));
    var titleElem = document.createElement('h4');
    titleElem.setAttribute('class', 'title');
    titleElem.innerHTML = option.title;
    fieldElem.appendChild(titleElem);
    var ulElem = document.createElement('ul');
    var items = option.items || [];
    var htmlStr = '';
    for (var i = 0; i < items.length; i++) {
        htmlStr += option.plainText ? '<li>' + items[i] + '</li>' :
            '<li><a href="' + items[i] + '" target="_blank">' + items[i] + '</a></li>';
    }
    ulElem.innerHTML = htmlStr;
    fieldElem.appendChild(ulElem);
    return fieldElem;
}
window.onload = function () {
    var mainElem = document.getElementById('main');
    if (!mainElem) return;
    mainElem.appendChild(createFieldElem({title: '最新地址', items: newestUrls}));
    if (highSpeedUrls.length) mainElem.appendChild(createFieldElem({title: '永久高速线路', items: highSpeedUrls, classStr: 'high-speed'}));
    mainElem.appendChild(createFieldElem({title: '发布页与官方入口', items: otherUrls}));
    mainElem.appendChild(createFieldElem({title: '发送邮件获得最新地址', items: emails, plainText: true}));
    mainElem.appendChild(createFieldElem({title: '注意事项', items: notices, plainText: true, classStr: 'desc'}));
};
