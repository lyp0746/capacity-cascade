# -*- coding: utf-8 -*-
"""capacity-cascade 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'capacity-cascade'

FRONT = [
    ('总纲\u3000现实中不存在无限', 'front_finitude.html', 'finitude'),
    ('执行摘要（Executive Summary）', 'front_executive_summary.html', 'execsummary'),
    ('前言\u3000为什么把“统一”降级为“同约束”', 'front_preface.html', 'preface'),
    ('十分钟读懂本书', 'front_quickstart.html', 'quickstart'),
    ('理论地图\u3000一份给读者的路线图', 'front_theorymap.html', 'theorymap'),
    ('术语、记号与断言分级速查', 'front_terms.html', 'terms'),
]

BACK = [
    ('结语\u3000一份开放的邀请', 'back_epilogue.html', 'apxe'),
    ('本系列（九本书）', 'back_popular_guide.html', 'apxp'),
    ('后记\u3000方法论的自我限定与伦理立场', 'back_postscript.html', 'apxp'),
    ('参考文献', 'back_references.html', 'apxr'),
    ('术语表', 'back_glossary.html', 'apxg'),
    ('附录 A\u3000形式化与证明', 'appendix_a.html', 'apxA'),
    ('附录 B\u3000数据与案例', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000可证伪登记簿', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000工具与清单', 'appendix_d.html', 'apxD'),
    ('附录 E\u3000增补：上游、边界与对话', 'appendix_e.html', 'apxE'),
    ('附录 F\u3000证据与数据缺口', 'appendix_f.html', 'apxF'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = False
EXTRA_TERMS = False

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
