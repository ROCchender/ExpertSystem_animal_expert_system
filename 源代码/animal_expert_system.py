#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# 有写有对应的说明
# 知识库（规则库）
# 规则格式：(规则名, ((条件1), (条件2), ...), ((结论1), (结论2), ...))
rules = [
    # R1: 如果动物有毛发，则动物是哺乳动物
    ('R1', (('animal', 'has', 'hair'),), (('animal', 'is', 'mammal'),)),
    # R2: 如果动物有奶，则动物是哺乳动物
    ('R2', (('animal', 'has', 'milk'),), (('animal', 'is', 'mammal'),)),
    # R3: 如果动物有羽毛，则动物是鸟
    ('R3', (('animal', 'has', 'feathers'),), (('animal', 'is', 'bird'),)),
    # R4: 如果动物会飞且会生蛋，则动物是鸟
    ('R4', (('animal', 'can', 'fly'), ('animal', 'can', 'lay eggs')), (('animal', 'is', 'bird'),)),
    # R5: 如果动物吃肉，则动物是食肉动物
    ('R5', (('animal', 'eats', 'meat'),), (('animal', 'is', 'carnivore'),)),
    # R6: 如果动物有锋利牙齿且有爪且眼向前方，则动物是食肉动物
    ('R6', (('animal', 'has', 'sharp teeth'), ('animal', 'has', 'claws'), ('animal', 'has', 'forward eyes')), 
           (('animal', 'is', 'carnivore'),)),
    # R7: 如果动物是哺乳动物且有蹄，则动物是有蹄类动物
    ('R7', (('animal', 'is', 'mammal'), ('animal', 'has', 'hooves')), (('animal', 'is', 'ungulate'),)),
    # R8: 如果动物是哺乳动物且反刍，则动物是有蹄类动物
    ('R8', (('animal', 'is', 'mammal'), ('animal', 'chews', 'cud')), (('animal', 'is', 'ungulate'),)),
    # R9: 如果动物是哺乳动物且是食肉动物且有黄褐色皮毛且有暗斑点，则动物是豹
    ('R9', (('animal', 'is', 'mammal'), ('animal', 'is', 'carnivore'), 
           ('animal', 'has', 'tawny color'), ('animal', 'has', 'dark spots')), 
           (('animal', 'is', 'cheetah'),)),
    # R10: 如果动物是哺乳动物且是食肉动物且有黄褐色皮毛且有黑色条纹，则动物是虎
    ('R10', (('animal', 'is', 'mammal'), ('animal', 'is', 'carnivore'), 
            ('animal', 'has', 'tawny color'), ('animal', 'has', 'black stripes')), 
            (('animal', 'is', 'tiger'),)),
    # R11: 如果动物是有蹄类动物且有长脖子且有长腿且有暗斑点，则动物是长颈鹿
    ('R11', (('animal', 'is', 'ungulate'), ('animal', 'has', 'long neck'), 
            ('animal', 'has', 'long legs'), ('animal', 'has', 'dark spots')), 
            (('animal', 'is', 'giraffe'),)),
    # R12: 如果动物是有蹄类动物且有黑色条纹，则动物是斑马
    ('R12', (('animal', 'is', 'ungulate'), ('animal', 'has', 'black stripes')), 
            (('animal', 'is', 'zebra'),)),
    # R13: 如果动物是鸟且不会飞且有长脖子且有长腿且有黑白二色，则动物是鸵鸟
    ('R13', (('animal', 'is', 'bird'), ('animal', 'cannot', 'fly'), 
            ('animal', 'has', 'long neck'), ('animal', 'has', 'long legs'), 
            ('animal', 'has', 'black and white color')), 
            (('animal', 'is', 'ostrich'),)),
    # R14: 如果动物是鸟且不会飞且会游泳且有黑白二色，则动物是企鹅
    ('R14', (('animal', 'is', 'bird'), ('animal', 'cannot', 'fly'), 
            ('animal', 'can', 'swim'), ('animal', 'has', 'black and white color')), 
            (('animal', 'is', 'penguin'),)),
    # R15: 如果动物是鸟且善飞，则动物是信天翁
    ('R15', (('animal', 'is', 'bird'), ('animal', 'is good at', 'flying')), 
            (('animal', 'is', 'albatross'),))
]


class ExpertSystem:
    """动物识别专家系统类"""
    
    def __init__(self):
        """初始化专家系统"""

        self.facts = set()

        self.rules = rules.copy() 
    
    def recall(self, fact):
        """判断事实是否在综合数据库中
        
        Args:
            fact: 要检查的事实
            
        Returns:
            如果事实在综合数据库中，返回该事实；否则返回None
        """
        if fact in self.facts:
            return fact
        return None
    
    def test_if(self, rule):
        """判断规则的前件是否全部在综合数据库中
        
        Args:
            rule: 规则元组
            
        Returns:
            如果规则的前件全部在综合数据库中，返回True；否则返回False
        """
        _, conditions, _ = rule
        for condition in conditions:
            if not self.recall(condition):
                return False
        return True
    
    def remember(self, fact):
        """将事实添加到综合数据库中
        
        Args:
            fact: 要添加的事实
            
        Returns:
            如果事实不在综合数据库中，添加它并返回该事实；否则返回None
        """
        if fact not in self.facts:
            self.facts.add(fact)
            return fact
        return None
    
    def use_then(self, rule):
        """应用规则的后件，将结论添加到综合数据库中
        
        Args:
            rule: 规则元组
            
        Returns:
            如果至少添加了一个新事实，返回True；否则返回False
        """
        rule_name, _, conclusions = rule
        success = False
        
        for conclusion in conclusions:
            if self.remember(conclusion):
                print(f"规则 {rule_name} 推导出: {conclusion}")
                success = True
        
        return success
    
    def try_rule(self, rule):
        """尝试应用规则
        
        Args:
            rule: 规则元组
            
        Returns:
            如果规则的前件全部在综合数据库中，且至少添加了一个新结论，返回True；否则返回False
        """
        if self.test_if(rule):
            return self.use_then(rule)
        return False
    
    def step_forward(self):
        """前向推理的一步，扫描规则库，应用第一条可用规则
        
        Returns:
            如果找到并应用了一条规则，返回True；否则返回False
        """
        for rule in self.rules:
            if self.try_rule(rule):
                return True
        return False
    
    def deduce(self):
        """正向推理机主函数
        
        Returns:
            如果至少应用了一条规则，返回True；否则返回False
        """
        progress = False
        
        while True:
            if self.step_forward():
                progress = True
            else:
                break
        
        return progress
    
    def add_fact(self, fact):
        """手动添加事实到综合数据库
        
        Args:
            fact: 要添加的事实
        """
        if self.remember(fact):
            print(f"已添加事实: {fact}")
        else:
            print(f"事实已存在: {fact}")
    
    def get_facts(self):
        """获取当前综合数据库中的所有事实
        
        Returns:
            综合数据库中的所有事实
        """
        return self.facts
    
    def clear_facts(self):
        """清空综合数据库"""
        self.facts.clear()
        print("综合数据库已清空")
    
    def print_facts(self):
        """打印当前综合数据库中的所有事实"""
        print("\n当前综合数据库中的事实:")
        for i, fact in enumerate(self.facts, 1):
            print(f"{i}. {fact}")
    
    def print_animal_facts(self):
        """打印与动物种类相关的事实（即动物是什么）"""
        print("\n推理结果:")
        animal_facts = [fact for fact in self.facts if fact[1] == 'is' and fact[0] == 'animal']
        
        if animal_facts:

            animal_facts.sort(key=lambda x: 0 if x[2] in ['mammal', 'bird', 'carnivore', 'ungulate'] else 1)
            for fact in animal_facts:
                print(f"{fact[0]} {fact[1]} {fact[2]}")
            
            print(f"\n结论: 该动物是 {animal_facts[-1][2]}")
        else:
            print("无法确定动物种类，请提供更多特征")
    
    # ---------------------- 规则库管理功能 ----------------------
    
    def add_rule(self, rule_name, conditions, conclusions):
        """添加新规则到规则库
        
        Args:
            rule_name: 规则名
            conditions: 规则前件（条件列表）
            conclusions: 规则后件（结论列表）
            
        Returns:
            如果规则添加成功，返回True；否则返回False
        """
        
        for rule in self.rules:
            if rule[0] == rule_name:
                print(f"规则名 {rule_name} 已存在")
                return False
        
        new_rule = (rule_name, tuple(conditions), tuple(conclusions))
        self.rules.append(new_rule)
        print(f"规则 {rule_name} 添加成功")
        return True
    
    def delete_rule(self, rule_name):
        """从规则库中删除指定规则
        
        Args:
            rule_name: 要删除的规则名
            
        Returns:
            如果规则删除成功，返回True；否则返回False
        """
        original_length = len(self.rules)
        self.rules = [rule for rule in self.rules if rule[0] != rule_name]
        
        if len(self.rules) < original_length:
            print(f"规则 {rule_name} 删除成功")
            return True
        else:
            print(f"规则名 {rule_name} 不存在")
            return False
    
    def update_rule(self, rule_name, conditions=None, conclusions=None):
        """更新规则库中的指定规则
        
        Args:
            rule_name: 要更新的规则名
            conditions: 新的规则前件（条件列表），如果为None则不更新
            conclusions: 新的规则后件（结论列表），如果为None则不更新
            
        Returns:
            如果规则更新成功，返回True；否则返回False
        """
        for i, rule in enumerate(self.rules):
            if rule[0] == rule_name:
                old_conditions, old_conclusions = rule[1], rule[2]
                new_conditions = tuple(conditions) if conditions else old_conditions
                new_conclusions = tuple(conclusions) if conclusions else old_conclusions
                
                self.rules[i] = (rule_name, new_conditions, new_conclusions)
                print(f"规则 {rule_name} 更新成功")
                return True
        
        print(f"规则名 {rule_name} 不存在")
        return False
    
    def print_rules(self):
        """打印规则库中的所有规则"""
        print("\n当前规则库中的规则:")
        if not self.rules:
            print("规则库为空")
            return
        
        for i, rule in enumerate(self.rules, 1):
            rule_name, conditions, conclusions = rule
            print(f"\n{i}. 规则 {rule_name}:")
            print(f"   前件: {conditions}")
            print(f"   后件: {conclusions}")
    
    # ---------------------- 反向推理功能 ----------------------
    
    def backward_deduce(self, goal):
        """反向推理机主函数
        
        Args:
            goal: 要验证的目标事实
            
        Returns:
            如果目标可以通过规则推导出来，返回True；否则返回False
        """
        print(f"\n开始反向推理目标: {goal}")
        
        if self.recall(goal):
            print(f"目标 {goal} 已在事实库中")
            return True
        
        relevant_rules = []
        for rule in self.rules:
            _, _, conclusions = rule
            if goal in conclusions:
                relevant_rules.append(rule)
        
        if not relevant_rules:
            print(f"没有找到可以推导出目标 {goal} 的规则")
            
            answer = input(f"请问 '{goal[1]} {goal[2]}' 是否为真？ (y/n): ").lower()
            if answer == 'y':
                self.add_fact(goal)
                return True
            else:
                return False
        
        for rule in relevant_rules:
            rule_name, conditions, _ = rule
            print(f"\n尝试使用规则 {rule_name} 推导目标 {goal}")
            
            all_conditions_met = True
            for condition in conditions:
                if not self.backward_deduce(condition):
                    all_conditions_met = False
                    break
            
            if all_conditions_met:
                self.remember(goal)
                print(f"规则 {rule_name} 验证成功，目标 {goal} 成立")
                return True
        
        print(f"无法通过规则推导目标 {goal}")
        return False


def main():
    """主函数，提供用户交互界面"""
    print("=" * 60)
    print("欢迎使用动物识别专家系统")
    print("=" * 60)
    print("本系统可以根据动物的特征识别7种动物：豹、虎、长颈鹿、斑马、鸵鸟、企鹅、信天翁")
    print("\n请输入动物的特征，系统将尝试识别动物种类。")
    print("\n可用的特征示例：")
    print("- 有毛发: (animal, has, hair)")
    print("- 有奶: (animal, has, milk)")
    print("- 有羽毛: (animal, has, feathers)")
    print("- 会飞: (animal, can, fly)")
    print("- 会生蛋: (animal, can, lay eggs)")
    print("- 吃肉: (animal, eats, meat)")
    print("- 有锋利牙齿: (animal, has, sharp teeth)")
    print("- 有爪: (animal, has, claws)")
    print("- 眼向前方: (animal, has, forward eyes)")
    print("- 有蹄: (animal, has, hooves)")
    print("- 反刍: (animal, chews, cud)")
    print("- 有黄褐色皮毛: (animal, has, tawny color)")
    print("- 有暗斑点: (animal, has, dark spots)")
    print("- 有黑色条纹: (animal, has, black stripes)")
    print("- 不会飞: (animal, cannot, fly)")
    print("- 有长脖子: (animal, has, long neck)")
    print("- 有长腿: (animal, has, long legs)")
    print("- 有黑白二色: (animal, has, black and white color)")
    print("- 会游泳: (animal, can, swim)")
    print("- 善飞: (animal, is good at, flying)")
    print("=" * 60)
    
    expert_system = ExpertSystem()
    
    while True:
        print("\n请选择操作：")
        print("1. 添加事实")
        print("2. 显示所有事实")
        print("3. 正向推理")
        print("4. 反向推理")
        print("5. 规则库管理")
        print("6. 清空事实")
        print("7. 退出系统")
        
        choice = input("请输入选项 (1-7): ")
        
        if choice == '1':        
            try:
                print("\n请输入动物特征（格式示例：has hair 或 can fly）：")
                feature = input("特征: ").strip().lower()
                
                parts = feature.split()
                if len(parts) < 2:
                    print("输入格式错误，请重新输入")
                    continue
                
                relation = parts[0]
                attribute = ' '.join(parts[1:])
                
                if relation == 'hasnt' or relation == 'doesn\'t' or relation == 'can\'t':
                    relation = 'cannot'
                    attribute = ' '.join(parts[2:])
                
                fact = ('animal', relation, attribute)
                expert_system.add_fact(fact)
                
            except Exception as e:
                print(f"输入错误: {e}")
                print("请使用正确的格式输入")
                
        elif choice == '2':
            expert_system.print_facts()
            
        elif choice == '3':
            print("\n开始推理...")
            if expert_system.deduce():
                print("\n推理完成！")
                expert_system.print_animal_facts()
            else:
                print("\n没有可用的规则，无法进行推理。")
                print("请添加更多事实后再次尝试。")
                expert_system.print_facts()
                
        elif choice == '4':
            animal_type = input("请输入要验证的动物类型 (如: mammal, bird, cheetah): ")
            goal = ('animal', 'is', animal_type)
            result = expert_system.backward_deduce(goal)
            if result:
                print(f"\n反向推理结果: 该动物是 {animal_type}")
            else:
                print(f"\n反向推理结果: 无法确定该动物是 {animal_type}")
                
        elif choice == '5':
            while True:
                print("\n" + "-"*40)
                print("规则库管理")
                print("-"*40)
                print("1. 显示所有规则")
                print("2. 添加新规则")
                print("3. 删除规则")
                print("4. 修改规则")
                print("5. 返回主菜单")
                print("-"*40)
                
                rule_choice = input("请输入操作 (1-5): ")
                
                if rule_choice == '1':
                    expert_system.print_rules()
                
                elif rule_choice == '2':
                    rule_name = input("请输入规则名 (如: R16): ")
                    
                    conditions = []
                    while True:
                        condition_input = input("请输入条件 (格式: relation attribute，如: has hair，按q结束): ").strip().lower()
                        if condition_input == 'q':
                            break
                        condition_parts = condition_input.split()
                        if len(condition_parts) < 2:
                            print("条件格式错误，请重新输入")
                            continue
                        relation = condition_parts[0]
                        attribute = ' '.join(condition_parts[1:])
                        conditions.append(('animal', relation, attribute))
                    
                    conclusions = []
                    while True:
                        conclusion_input = input("请输入结论 (格式: relation attribute，如: is mammal，按q结束): ").strip().lower()
                        if conclusion_input == 'q':
                            break
                        conclusion_parts = conclusion_input.split()
                        if len(conclusion_parts) < 2:
                            print("结论格式错误，请重新输入")
                            continue
                        relation = conclusion_parts[0]
                        attribute = ' '.join(conclusion_parts[1:])
                        conclusions.append(('animal', relation, attribute))
                    
                    expert_system.add_rule(rule_name, conditions, conclusions)
                
                elif rule_choice == '3':
                    rule_name = input("请输入要删除的规则名: ")
                    expert_system.delete_rule(rule_name)
                
                elif rule_choice == '4':
                    rule_name = input("请输入要修改的规则名: ")
                    
                    update_conditions = input("是否修改规则条件? (y/n): ").lower() == 'y'
                    conditions = None
                    if update_conditions:
                        conditions = []
                        while True:
                            condition_input = input("请输入条件 (格式: relation attribute，如: has hair，按q结束): ").strip().lower()
                            if condition_input == 'q':
                                break
                            condition_parts = condition_input.split()
                            if len(condition_parts) < 2:
                                print("条件格式错误，请重新输入")
                                continue
                            relation = condition_parts[0]
                            attribute = ' '.join(condition_parts[1:])
                            conditions.append(('animal', relation, attribute))
                    
                    update_conclusions = input("是否修改规则结论? (y/n): ").lower() == 'y'
                    conclusions = None
                    if update_conclusions:
                        conclusions = []
                        while True:
                            conclusion_input = input("请输入结论 (格式: relation attribute，如: is mammal，按q结束): ").strip().lower()
                            if conclusion_input == 'q':
                                break
                            conclusion_parts = conclusion_input.split()
                            if len(conclusion_parts) < 2:
                                print("结论格式错误，请重新输入")
                                continue
                            relation = conclusion_parts[0]
                            attribute = ' '.join(conclusion_parts[1:])
                            conclusions.append(('animal', relation, attribute))
                    
                    expert_system.update_rule(rule_name, conditions, conclusions)
                
                elif rule_choice == '5':
                    break
                
                else:
                    print("无效的选择，请重新输入。")
        
        elif choice == '6':
            expert_system.clear_facts()
            
        elif choice == '7':
            print("\n感谢使用动物识别专家系统，再见！")
            break
            
        else:
            print("\n无效的选项，请重新输入")


if __name__ == "__main__":
    main()
