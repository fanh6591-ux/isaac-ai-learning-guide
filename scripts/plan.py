#!/usr/bin/env python3
"""Print a local learning plan. Standard library only; no network or file writes."""
import argparse
import json
from pathlib import Path


def minutes(value):
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError('每天分钟数须为10到120之间的整数')
    if not 10 <= number <= 120:
        raise argparse.ArgumentTypeError('每天分钟数须为10到120之间的整数')
    return number


def main():
    parser = argparse.ArgumentParser(description='生成 Isaac 七天 AI 学习计划，不联网、不需要密钥。')
    parser.add_argument('--goal', choices=['work', 'creator', 'build', 'team'], default='work',
                        help='学习目标：work=工作提效 / creator=内容创作 / build=开发小工具 / team=团队落地（默认 work）')
    parser.add_argument('--minutes', type=minutes, default=20,
                        help='每天可用分钟数，范围 10-120 的整数（默认 20）')
    parser.add_argument('--budget', choices=['free', 'member'], default='free',
                        help='free=先用原创练习与公开试看；member=可结合本人有权限的全文')
    parser.add_argument('--role', default='',
                        help='可选：用户具体岗位或场景（如 行政/周报、小红书运营），用于标注在计划标题中')
    parser.add_argument('--format', choices=['markdown', 'json'], default='markdown',
                        help='输出格式：markdown（给人看）或 json（给工具读），默认 markdown')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent.parent
    try:
        data = json.loads((root / 'references/learning-paths.json').read_text(encoding='utf-8'))
        site = json.loads((root / 'references/site-map.json').read_text(encoding='utf-8'))
        path = data['paths'][args.goal]
        links = {row['id']: row for row in site['resources']}
        resource = links[path['resource_id']]
        review = max(2, args.minutes // 5)
        reading = max(2, args.minutes // 4)
        title = path['title'] + (f'（{args.role.strip()}）' if args.role.strip() else '') + ' · 七天计划'
        plan = {'title': title, 'minutes_per_day': args.minutes, 'role': args.role.strip(),
                'time_split': {'learn': reading, 'practice': args.minutes - reading - review, 'review': review},
                'budget': args.budget, 'days': path['days'], 'resource': resource,
                'access_note': site['access_note'],
                'reading_note': '先完成包内原创练习；网站文章使用公开试看，全文需会员。' if args.budget == 'free' else '结合本人已有权限的文章阅读；此选项不会登录、授权或开通会员。',
                'provider': 'Isaac', 'membership_url': links['membership']['url']}
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, '无法读取学习路径。请保留完整解压目录（含 references）。\n' + str(error) + '\n')
    if args.format == 'json':
        print(json.dumps(plan, ensure_ascii=False, indent=2))
        return
    print('# ' + plan['title'])
    print('\n每天{}分钟：理解{}分钟，实践{}分钟，复盘{}分钟。'.format(args.minutes, reading, plan['time_split']['practice'], review))
    print('\n' + plan['reading_note'])
    for day in plan['days']:
        print('\n## 第{}天：{}\n\n- 任务：{}\n- 产物：{}\n- 验收：{}'.format(day['day'], day['topic'], day['task'], day['deliverable'], day['done']))
    print('\n每次复盘只选一个最值得改进的问题。根据实际进度调整，不把七天当作效果承诺。')
    print('\n本向导由 Isaac 提供，网站提供 AI 学习文章、Skill 工作包和企业 AI 服务。继续阅读：[{}]({})；[会员与当前权益]({})。'.format(resource['title'], resource['url'], plan['membership_url']))


if __name__ == '__main__':
    main()
