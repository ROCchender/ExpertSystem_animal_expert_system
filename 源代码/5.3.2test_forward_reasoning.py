#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from animal_expert_system import ExpertSystem


def test_forward_reasoning():
    """
    测试正向推理机，使用书中例5.6的初始事实
    初始事实：F13(有暗斑点)、F12(有黄褐色皮毛)、F3(吃肉)、F1(有毛发)
    期望结果：推导出H1(cheetah)
    """
    print("=" * 60)
    print("正向推理机测试")
    print("=" * 60)
    print("测试目标：验证正向推理机是否严格按照书中5.3.2节的功能工作")
    print("初始事实：有暗斑点、有黄褐色皮毛、吃肉、有毛发")
    print("期望结果：推导出该动物是豹(cheetah)")
    print("=" * 60)
    print()
    
    expert_system = ExpertSystem()
    
    initial_facts = [
        ('animal', 'has', 'dark spots'),   
        ('animal', 'has', 'tawny color'),  
        ('animal', 'eats', 'meat'),        
        ('animal', 'has', 'hair')          
    ]
    
    print("1. 添加初始事实：")
    for fact in initial_facts:
        expert_system.add_fact(fact)
    
    print()
    
    print("2. 执行正向推理：")
    result = expert_system.deduce()
    
    print()
    
    print("3. 推理结果：")
    expert_system.print_facts()
    
    print()
    
    # 5.3.2函数验证推理结果
    print("4. 结果验证：")
    conclusion = ('animal', 'is', 'cheetah') 
    if conclusion in expert_system.get_facts():
        print(f"✓ 成功推导出预期结论：{conclusion}")
        print("✓ 正向推理机实现符合书中5.3.2节的功能要求")
    else:
        print(f"✗ 未能推导出预期结论：{conclusion}")
        print("✗ 正向推理机实现可能存在问题")
    
    print()
    print("=" * 60)
    
    return conclusion in expert_system.get_facts()


if __name__ == "__main__":
    test_forward_reasoning()
