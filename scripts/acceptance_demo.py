"""Offline acceptance checks for a fictional reading club. No network or credentials."""
from dataclasses import dataclass, field
from datetime import date, timedelta

DAY = date(2026, 12, 18)  # Fixed fixture date in the club's local timezone.
RECIPIENT = '示範收件箱'
TASK = '紙風車讀書會週報'


@dataclass
class Inbox:
    messages: dict[str, tuple[str, str]] = field(default_factory=dict)
    alerts: list[str] = field(default_factory=list)

    def send(self, recipient, text):
        message_id = f'demo-{len(self.messages) + 1}'
        self.messages[message_id] = (recipient, text)
        return message_id

    def read(self, message_id):
        return self.messages.get(message_id)


def run(inbox, source_date, counts, expected_date=DAY):
    """Only failures produce an extra alert. Never retry an ambiguous delivery."""
    def fail(step, reason):
        inbox.alerts.append(f'{TASK}｜{step}｜{reason}')
        return False

    if source_date != expected_date:
        return fail('資料日期', f'預期 {expected_date}，收到 {source_date}')
    if len(counts) != 2 or any(type(n) is not int or n < 0 for n in counts):
        return fail('來源欄位', '兩組心得篇數都必須是非負整數')

    parts = [f'1/2 {TASK} · {source_date}',
             f'2/2 甲組 {counts[0]} 篇，乙組 {counts[1]} 篇，共 {sum(counts)} 篇']
    receipts = [inbox.send(RECIPIENT, text) for text in parts]
    if not all(receipts) or len(set(receipts)) != len(parts):
        return fail('發送收據', '訊息 ID 缺漏或重複')
    for index, (message_id, expected) in enumerate(zip(receipts, parts), 1):
        result = inbox.read(message_id)
        if result is None:
            return fail('讀回', f'找不到第 {index} 段（{message_id}）')
        recipient, actual = result
        if recipient != RECIPIENT:
            return fail('收件對象', f'第 {index} 段的收件箱不符')
        if actual != expected:
            return fail('內容比對', f'第 {index} 段文字或順序不符')
    return True


class MissingPartInbox(Inbox):
    """A receipt exists, but the second message is missing on readback."""
    def read(self, message_id):
        return None if message_id == 'demo-2' else super().read(message_id)


def main():
    scenarios = [
        ('完整送達', Inbox(), DAY, True, 2, None),
        ('資料過期', Inbox(), DAY - timedelta(days=7), False, 0, '資料日期'),
        ('漏收一段', MissingPartInbox(), DAY, False, 2, '讀回'),
    ]
    errors = 0
    for name, inbox, day, expected, sent, stage in scenarios:
        passed = run(inbox, day, (2, 3))
        alerts_ok = not inbox.alerts if stage is None else (
            len(inbox.alerts) == 1 and inbox.alerts[0].startswith(f'{TASK}｜{stage}｜'))
        matched = passed == expected and len(inbox.messages) == sent and alerts_ok
        errors += int(not matched)
        result = '驗收通過' if passed else '驗收失敗'
        print(f'{"PASS" if matched else "FAIL"}  {name}  {result}，模擬發送 {len(inbox.messages)} 段，提醒 {len(inbox.alerts)} 次')
        for alert in inbox.alerts:
            print(f'      {alert}')
    return int(errors != 0)


if __name__ == '__main__':
    raise SystemExit(main())
