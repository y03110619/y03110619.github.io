/* Auto-synced from https://huangguotv.github.io/publish.js (SPEED_LINES) */
var subdomains = [
    'dvel8i',
    'ibeu',
    'ey7e',
    'er82r',
    'd2f1636icqru0f'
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
/* 完整主机列表：内核按原样使用，不再做 subdomains x urls 交叉拼装 */
var urls = [
    'dvel8i.cauwveawp.cc/',
    'ibeu.rkwaiywm.cc/',
    'ey7e.cauwveawp.cc/',
    'er82r.rkwaiywm.cc/',
    'd2f1636icqru0f.cloudfront.net/'
];
var JumpPage = "";
var newestUrls = [
    'https://dvel8i.cauwveawp.cc/',
    'https://ibeu.rkwaiywm.cc/',
    'https://ey7e.cauwveawp.cc/',
    'https://er82r.rkwaiywm.cc/',
    'https://d2f1636icqru0f.cloudfront.net/'
];
var otherUrls = [
    'https://y03110619.github.io/',
    'https://huangguotv.github.io/',
];
var highSpeedUrls = [
    'https://dvel8i.cauwveawp.cc/',
    'https://ibeu.rkwaiywm.cc/',
    'https://ey7e.cauwveawp.cc/',
    'https://er82r.rkwaiywm.cc/',
    'https://d2f1636icqru0f.cloudfront.net/'
];
var foreverUrls = [
    'https://y03110619.github.io/',
    'https://huangguotv.github.io/',
];
var notices = [
    '* 本页由官方 GitHub 发布页 SPEED_LINES 自动同步，精确输出当前线路。',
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
    mainElem.appendChild(createFieldElem({title: '最新线路', items: newestUrls}));
    mainElem.appendChild(createFieldElem({title: '发布页与官方入口', items: otherUrls}));
    mainElem.appendChild(createFieldElem({title: '发送邮件获得最新地址', items: emails, plainText: true}));
    mainElem.appendChild(createFieldElem({title: '注意事项', items: notices, plainText: true, classStr: 'desc'}));
};
