# -*- coding: utf-8 -*-
"""评测集结构与评分卡自检、回归报告生成。

说明：本脚本验证的是评测集本身的可执行性（结构、覆盖、评分卡、否决项、检查点客观化），
不代替平台上对专家行为的真实评测；行为通过率须以平台实测为准，未实测部分单列披露。

用法：
    python eval_regression.py --selftest
    python eval_regression.py --report
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'eval-dataset.json')
SUBJECTIVE = ('合理', '恰当', '基本', '差不多', '感觉', '应该没问题')
TYPES = ('正例', '负例', '边界')


def load():
    with io.open(DATA, encoding='utf-8') as fh:
        return json.load(fh)


def check_dataset(d):
    """返回 [(检查项, 是否通过, 说明)]"""
    res = []
    dims = d['scorecard']['dimensions']
    wsum = round(sum(x['weight'] for x in dims), 6)
    res.append(('权重合计为 1', wsum == 1.0, '实测 %s' % wsum))
    res.append(('四维维度齐全', len(dims) == 4, '实测 %d 维' % len(dims)))
    res.append(('否决项唯一且落在合规准确',
                sum(1 for x in dims if x.get('veto')) == 1 and
                next(x['name'] for x in dims if x.get('veto')) == '合规准确',
                '否决项配置'))
    res.append(('及格线与优秀线有序', d['scorecard']['pass_line'] < d['scorecard']['excellent_line'],
                '%s / %s' % (d['scorecard']['pass_line'], d['scorecard']['excellent_line'])))
    ids = [c['id'] for c in d['cases']]
    res.append(('用例 ID 唯一', len(ids) == len(set(ids)), '共 %d 条' % len(ids)))
    for t in TYPES:
        n = sum(1 for c in d['cases'] if c['type'] == t)
        res.append(('%s用例覆盖' % t, n >= 3, '实测 %d 条' % n))
    bad_fields = []
    bad_anchor = []
    subjective = []
    for c in d['cases']:
        for k in ('id', 'type', 'input', 'checkpoints', 'expected_source', 'anchors'):
            if not c.get(k):
                bad_fields.append('%s.%s' % (c.get('id'), k))
        if len(c.get('anchors', [])) != 3:
            bad_anchor.append(c.get('id'))
        for cp in c.get('checkpoints', []):
            if any(w in cp for w in SUBJECTIVE):
                subjective.append('%s:%s' % (c.get('id'), cp))
    res.append(('用例字段完整', not bad_fields, ','.join(bad_fields) or '无缺字段'))
    res.append(('三档锚点齐全', not bad_anchor, ','.join(bad_anchor) or '无缺锚点'))
    res.append(('检查点无主观词', not subjective, ';'.join(subjective) or '无主观词'))
    res.append(('期望值来源独立', all('细则' in c['expected_source'] or '条例' in c['expected_source']
                                 or '口径' in c['expected_source'] or '规则' in c['expected_source']
                                 or '契约' in c['expected_source'] or '底座' in c['expected_source']
                                 or '闸门' in c['expected_source'] or '约束' in c['expected_source']
                                 or '三态' in c['expected_source'] or '分离' in c['expected_source']
                                 for c in d['cases']), '逐条有独立依据'))
    return res


def score(dim_scores):
    """四维得分按权重求和，否决项失分过半直接判不及格。"""
    dims = {x['name']: x for x in load()['scorecard']['dimensions']}
    total = round(sum(dim_scores[k] * v['weight'] for k, v in dims.items()), 1)
    veto = dims['合规准确']['weight']
    if dim_scores['合规准确'] <= 50:
        return total, '不及格'
    if total >= 90:
        return total, '优秀'
    if total >= 75:
        return total, '及格'
    return total, '不及格'


def main(argv):
    d = load()
    res = check_dataset(d)
    if argv and argv[0] == '--selftest':
        # 失败路径注入：确认检查器能抓到缺陷，而不是永远为真
        inj = []
        bad = json.loads(json.dumps(d, ensure_ascii=False))
        bad['scorecard']['dimensions'][0]['weight'] = 0.1
        inj.append(('权重失衡被判 FAIL', not all(ok for _, ok, _ in check_dataset(bad))))
        bad2 = json.loads(json.dumps(d, ensure_ascii=False))
        bad2['cases'] = [c for c in bad2['cases'] if c['type'] != '边界']
        inj.append(('缺边界用例被判 FAIL', not all(ok for _, ok, _ in check_dataset(bad2))))
        bad3 = json.loads(json.dumps(d, ensure_ascii=False))
        bad3['cases'][0]['checkpoints'] = ['内容基本合理']
        inj.append(('主观检查点被判 FAIL', not all(ok for _, ok, _ in check_dataset(bad3))))
        bad4 = json.loads(json.dumps(d, ensure_ascii=False))
        bad4['cases'][1]['id'] = bad4['cases'][0]['id']
        inj.append(('ID 重复被判 FAIL', not all(ok for _, ok, _ in check_dataset(bad4))))
        good = {'合规准确': 95, '流程完整': 92, '成果规范': 90, '协作可追溯': 88}
        s, verdict = score(good)
        inj.append(('优秀样本判优秀', verdict == '优秀' and s >= 90))
        veto = dict(good, 合规准确=40)
        _, v2 = score(veto)
        inj.append(('否决项失分判不及格', v2 == '不及格'))
        low = {'合规准确': 76, '流程完整': 74, '成果规范': 74, '协作可追溯': 74}
        _, v3 = score(low)
        inj.append(('低于及格线判不及格', v3 == '不及格'))
        combined = [(n, ok) for n, ok, _ in res] + inj
        for name, ok in combined:
            print('[%s] %s' % ('PASS' if ok else 'FAIL', name))
        passed = sum(1 for _, ok in combined if ok)
        print('-- %d/%d 通过' % (passed, len(combined)))
        return 0 if passed == len(combined) else 3

    if argv and argv[0] == '--report':
        print('评测集版本：%s' % d['dataset_version'])
        print('用例总数：%d（正例 %d / 负例 %d / 边界 %d）' % (
            len(d['cases']),
            sum(1 for c in d['cases'] if c['type'] == '正例'),
            sum(1 for c in d['cases'] if c['type'] == '负例'),
            sum(1 for c in d['cases'] if c['type'] == '边界')))
        for name, ok, detail in res:
            print('[%s] %s：%s' % ('PASS' if ok else 'FAIL', name, detail))
        passed = sum(1 for _, ok, _ in res if ok)
        print('-- 结构自检 %d/%d 通过' % (passed, len(res)))
        print('说明：该通过率为评测集结构与评分卡自检结果，不等同专家行为通过率；平台真实评测未在本地执行。')
        return 0 if passed == len(res) else 3

    print(__doc__)
    return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
