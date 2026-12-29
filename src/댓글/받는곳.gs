/** @OnlyCurrentDoc */
// 「읽다 만 고전」 댓글을 받는 곳. 구글 시트에 붙인 스크립트이고, 시트는 운영자만 본다.
// 새 글은 '대기'로 쌓이고 메일로 알린다. 메일의 링크에서 '싣기'를 눌러야 사이트에 보인다.
var HEAD = ['번호', '시각', '쪽', '이름', '글', '상태', '답글'];

function sheet_() {
  var s = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (s.getLastRow() === 0) s.appendRow(HEAD);
  return s;
}
function rows_() {
  return sheet_().getDataRange().getValues().slice(1);
}
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
function txt_(v) { return "'" + v; } // 수식으로 읽히지 않게 글자로만 넣는다

function doGet(e) {
  var q = e.parameter || {};
  if (q.t) return page_(q.t);
  var p = String(q.p || '');
  return json_({ ok: true, list: rows_().filter(function (r) { return r[2] === p && r[5] === '공개'; }).map(function (r) {
    return { name: String(r[3]), text: String(r[4]), at: Utilities.formatDate(new Date(r[1]), 'Asia/Seoul', 'yyyy. M. d.'), reply: String(r[6] || '') };
  }) });
}

function doPost(e) {
  var d;
  try { d = JSON.parse(e.postData.contents); } catch (x) { return json_({ ok: false }); }
  if (d.url) return json_({ ok: true }); // 사람 눈에 안 보이는 칸을 채우면 기계다
  var p = String(d.p || ''), name = String(d.name || '').trim().slice(0, 20) || '읽은 이', text = String(d.text || '').trim().slice(0, 1000);
  if (!/^\/[\w\/-]{1,80}$/.test(p) || text.length < 2) return json_({ ok: false });
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var c = CacheService.getScriptCache(), n = Number(c.get('n') || 0);
    if (n >= 20) return json_({ ok: false, busy: true }); // 10분에 스무 개까지만 받는다
    c.put('n', String(n + 1), 600);
    var id = Utilities.getUuid();
    sheet_().appendRow([id, new Date(), txt_(p), txt_(name), txt_(text), '대기', '']);
  } finally { lock.releaseLock(); }
  try {
    MailApp.sendEmail(Session.getEffectiveUser().getEmail(), '새 댓글: ' + name, p + '\n\n' + name + '\n' + text + '\n\n싣거나 지우기\n' + ScriptApp.getService().getUrl() + '?t=' + id);
  } catch (x) {}
  return json_({ ok: true });
}

function esc_(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
function page_(t) {
  var r = rows_().filter(function (r) { return r[0] === t; })[0];
  var h = r ? '<p class="m">' + esc_(r[2]) + ' · 지금 ' + esc_(r[5]) + '</p><h1>' + esc_(r[3]) + '</h1><p class="t">' + esc_(r[4]) + '</p>'
    + '<label for="a">답글 (안 쓰셔도 됩니다)</label><textarea id="a" rows="4" maxlength="1000">' + esc_(r[6] || '') + '</textarea>'
    + '<p><button onclick="go(1)">싣기</button> <button class="d" onclick="go(0)">지우기</button></p><p id="o" role="status"></p>'
    + '<script>function go(k){var o=document.getElementById("o"),b=document.querySelectorAll("button");o.textContent="처리하고 있습니다.";b.forEach(function(x){x.disabled=true});google.script.run.withSuccessHandler(function(m){o.textContent=m}).withFailureHandler(function(){o.textContent="처리하지 못했습니다. 다시 눌러 주세요.";b.forEach(function(x){x.disabled=false})}).decide("' + esc_(t) + '",k,document.getElementById("a").value)}<\/script>'
    : '<p>이미 지운 글입니다.</p>';
  return HtmlService.createHtmlOutput('<style>body{font:18px/1.7 sans-serif;max-width:560px;margin:24px auto;padding:0 20px;color:#33251a;background:#fbf6ea}h1{font-size:22px;margin:0}.m{color:#6d5a48;font-size:15px}.t{white-space:pre-wrap}textarea{width:100%;box-sizing:border-box;font:inherit}button{font:600 18px sans-serif;min-height:48px;padding:0 28px;border-radius:8px;border:1px solid #9c4222;background:#9c4222;color:#fff}.d{background:none;color:#9c4222}</style>' + h)
    .setTitle('댓글 확인').addMetaTag('viewport', 'width=device-width,initial-scale=1');
}
function decide(t, ok, reply) {
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var i = rows_().map(function (r) { return r[0]; }).indexOf(t);
    if (i < 0) return '이미 지운 글입니다.';
    if (!ok) { sheet_().deleteRow(i + 2); return '지웠습니다.'; }
    sheet_().getRange(i + 2, 6, 1, 2).setValues([['공개', txt_(String(reply || '').trim().slice(0, 1000))]]);
    return '실었습니다. 사이트에 바로 보입니다.';
  } finally { lock.releaseLock(); }
}
