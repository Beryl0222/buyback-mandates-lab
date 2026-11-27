"""检查离线资料的格式、引用和业务时点。"""
from pathlib import Path
import unittest

from inspect_inputs import read_table


DATA = Path(__file__).resolve().parents[1] / "data"
FIELDS = {
    'mandates': ['plan', 'issuer', 'security', 'from_day', 'through_day', 'price_cap', 'share_cap', 'fund'],
    'windows': ['issuer', 'day', 'start', 'end', 'share_cap'],
    'cash_accounts': ['fund', 'type', 'issuer', 'start', 'end', 'opening'],
    'order_intent': ['id', 'previous', 'received_at', 'security', 'limit', 'legs', 'kind'],
    'broker_feed': ['seq', 'id', 'arrived', 'broker_order', 'intent', 'kind', 'prior', 'quantity', 'price', 'fee', 'due', 'batch'],
    'bank_feed': ['bank_ref', 'arrived', 'batch', 'fund', 'kind', 'amount', 'payment_id'],
}


class InputBundleTest(unittest.TestCase):
    def test_csv_contract(self):
        self.assertEqual({p.stem for p in DATA.glob("*.csv")}, set(FIELDS))
        for name, expected in FIELDS.items():
            with self.subTest(table=name):
                fields, rows = read_table(DATA, name)
                self.assertEqual(fields, expected)
                self.assertTrue(rows)
                self.assertTrue(all(None not in row and None not in row.values() for row in rows))

    def test_related_source_records(self):
        _, records = read_table(DATA, 'broker_feed')
        events = {row['id']: row for row in records}
        _, records = read_table(DATA, 'bank_feed')
        bank = {row['bank_ref']: row for row in records}
        _, records = read_table(DATA, 'cash_accounts')
        funds = {row['fund']: row for row in records}
        self.assertLess(events['E2']['arrived'], events['E3']['arrived'])
        _, records = read_table(DATA, 'order_intent')
        intents = {row['id']: row for row in records}
        self.assertEqual(events['E11']['intent'], intents['O7']['id'])
        self.assertLess(intents['O7']['received_at'], events['E10']['arrived'])
        self.assertLess(events['E10']['arrived'], events['E11']['arrived'])
        self.assertGreater(events['E6']['arrived'], bank['BA2']['arrived'])
        self.assertGreater(events['E5']['due'], funds['L-1']['end'])


if __name__ == "__main__":
    unittest.main()
