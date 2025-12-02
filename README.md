# 动物识别专家系统

## 打包说明

### 1. 安装依赖
```bash
pip install cx_Freeze
```

### 2. 配置打包脚本
项目已包含`setup.py`文件，用于配置cx_Freeze打包选项。主要配置项包括：

- **主脚本文件**：`源代码/animal_expert_system.py`
- **生成的可执行文件**：`animal_expert_system.exe`
- **快捷方式**：在桌面创建名为"动物识别专家系统"的快捷方式

### 3. 执行打包命令

#### 3.1 生成可执行文件
在项目根目录下执行以下命令：
```bash
python setup.py build
```

打包完成后，可执行文件将生成在`build`目录下。

#### 3.2 生成安装程序（可选）
如果需要生成Windows安装程序（.msi文件），可执行以下命令：
```bash
python setup.py bdist_msi
```

安装程序将生成在`dist`目录下。

### 4. 运行程序

直接双击生成的`animal_expert_system.exe`文件即可运行动物识别专家系统。

## 项目简介

本项目实现了一个基于产生式系统的动物识别专家系统，能够根据用户提供的动物特征，通过正向推理和反向推理两种方式识别出7种动物：豹、虎、长颈鹿、斑马、鸵鸟、企鹅和信天翁。

系统采用Python语言实现，不依赖任何人工智能语言或工具，完全基于产生式规则和推理算法构建实现。

## 系统功能

1. **知识库管理**：
   - 支持添加、删除、修改规则
   - 显示所有规则
   - 使用标准产生式规则表示

2. **综合数据库**：
   - 存储动物特征事实
   - 支持添加、查询、清空事实
   - 自动去重功能

3. **推理机**：
   - 正向推理（数据驱动）
   - 反向推理（目标驱动）

4. **用户界面**：
   - 命令行交互界面
   - 友好的输入输出格式
   - 详细的操作说明

## 1. 系统概述

本设计实现了一个基于产生式系统的动物识别专家系统，该系统能够根据用户提供的动物特征，通过正向推理识别出7种动物：豹、虎、长颈鹿、斑马、鸵鸟、企鹅和信天翁。

系统采用Python语言实现，不依赖任何人工智能语言或工具，完全基于产生式规则和正向推理算法构建。

## 2. 知识库设计

### 2.1 规则格式

知识库采用产生式规则表示，每条规则包含三个部分：
- 规则名：唯一标识一条规则
- 前件（条件）：规则的前提条件，由多个事实组成的列表
- 后件（结论）：规则的推理结果，由多个事实组成的列表

在Python中，规则使用元组表示，格式为：
```python
(规则名, ((条件1), (条件2), ...), ((结论1), (结论2), ...))
```

其中，每个条件和结论都是一个三元组，表示为：
```python
(对象, 关系, 属性)
```

例如：
```python
('R1', (('animal', 'has', 'hair'),), (('animal', 'is', 'mammal'),))
```
表示规则R1：如果动物有毛发，则动物是哺乳动物。

### 2.2 规则库实现

规则库使用Python列表存储，包含了15条规则：

```python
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
```

## 3. 综合数据库设计

### 3.1 数据结构

综合数据库（事实表）用于存储已知事实和推理过程中产生的新事实。在本系统中，综合数据库使用Python的集合（set）实现，因为集合具有以下优点：

- 自动去重，避免重复事实
- O(1)时间复杂度的成员检查，提高推理效率
- 无序存储，符合事实之间的逻辑关系

每个事实表示为一个三元组（对象, 关系, 属性），例如：
```python
('animal', 'has', 'hair')  # 动物有毛发
('animal', 'is', 'mammal')  # 动物是哺乳动物
```

### 3.2 数据管理

综合数据库提供了以下操作：

- 添加事实：将新事实添加到数据库中
- 检查事实：判断某个事实是否在数据库中
- 获取所有事实：获取当前数据库中的所有事实
- 清空数据库：删除所有事实

这些操作通过`ExpertSystem`类中的方法实现：

```python
# 添加事实
def remember(self, fact):
    if fact not in self.facts:
        self.facts.add(fact)
        return fact
    return None

# 检查事实
def recall(self, fact):
    if fact in self.facts:
        return fact
    return None

# 获取所有事实
def get_facts(self):
    return self.facts

# 清空数据库
def clear_facts(self):
    self.facts.clear()
```

## 4. 推理机设计

### 4.1 正向推理算法

本系统采用正向推理（数据驱动）策略，推理过程如下：

1. 从用户提供的初始事实出发
2. 扫描规则库，寻找前件全部匹配的规则
3. 应用匹配的规则，将后件添加到综合数据库中
4. 重复步骤2和3，直到没有新的规则可以应用或达到目标

### 4.2 推理函数实现

推理机由多个函数组成，每个函数负责推理过程的一个特定步骤：

#### 4.2.1 `test_if(rule)`

判断规则的前件是否全部在综合数据库中：

```python
def test_if(self, rule):
    _, conditions, _ = rule
    for condition in conditions:
        if not self.recall(condition):
            return False
    return True
```

#### 4.2.2 `use_then(rule)`

应用规则的后件，将结论添加到综合数据库中：

```python
def use_then(self, rule):
    rule_name, _, conclusions = rule
    success = False
    
    for conclusion in conclusions:
        if self.remember(conclusion):
            print(f"规则 {rule_name} 推导出: {conclusion}")
            success = True
    
    return success
```

#### 4.2.3 `try_rule(rule)`

尝试应用规则：

```python
def try_rule(self, rule):
    if self.test_if(rule):
        return self.use_then(rule)
    return False
```

#### 4.2.4 `step_forward()`

前向推理的一步，扫描规则库，应用第一条可用规则：

```python
def step_forward(self):
    for rule in self.rules:
        if self.try_rule(rule):
            return True
    return False
```

#### 4.2.5 `deduce()`

正向推理机主函数，持续应用规则直到没有新的规则可以应用：

```python
def deduce(self):
    progress = False
    
    while True:
        if self.step_forward():
            progress = True
        else:
            break
    
    return progress
```

### 4.3 冲突消解策略

当多个规则的前件都匹配当前综合数据库时，系统需要选择一条规则执行，这就是冲突消解。本系统采用的冲突消解策略是：

- **顺序选择策略**：按照规则在规则库中的顺序，选择第一条可用规则

这种策略实现简单，符合人类的推理习惯。

### 4.4 反向推理机

系统还实现了反向推理功能，允许用户验证特定的结论是否成立。反向推理的基本思路是：

1. **验证目标**：检查目标是否已经在综合数据库中
2. **寻找规则**：如果目标不在数据库中，寻找所有可以推导出该目标的规则
3. **验证规则条件**：对每个找到的规则，递归验证其前提条件
4. **用户交互**：如果无法找到规则验证目标，向用户询问该目标是否成立

#### 核心函数

- `backward_deduce(goal)`：反向推理机主函数，验证指定目标是否成立

#### 反向推理算法

```
function backward_deduce(goal):
    if goal is in facts:
        return True
    
    # 查找所有后件包含目标的规则
    relevant_rules = find_rules_with_conclusion(goal)
    
    if no relevant_rules:
        # 向用户询问目标是否为真
        answer = ask_user(goal)
        if answer is yes:
            add_fact(goal)
            return True
        else:
            return False
    
    # 尝试使用每条相关规则
    for rule in relevant_rules:
        conditions = rule.conditions
        
        # 验证规则的所有条件
        all_conditions_met = True
        for condition in conditions:
            if not backward_deduce(condition):
                all_conditions_met = False
                break
        
        if all_conditions_met:
            add_fact(goal)
            return True
    
    return False
```

## 5. 规则库管理功能

系统提供了完整的规则库管理功能，允许用户动态地修改、添加和删除规则。

### 5.1 规则操作功能

#### 1. 添加规则
- **功能**：允许用户添加新的推理规则
- **参数**：规则名、规则前件（条件列表）、规则后件（结论列表）
- **约束**：规则名必须唯一

#### 2. 删除规则
- **功能**：允许用户从规则库中删除指定规则
- **参数**：规则名
- **约束**：规则名必须存在

#### 3. 修改规则
- **功能**：允许用户修改现有规则的条件或结论
- **参数**：规则名、新条件（可选）、新结论（可选）
- **约束**：规则名必须存在

#### 4. 显示规则
- **功能**：显示当前规则库中的所有规则

### 5.2 核心函数

- `add_rule(rule_name, conditions, conclusions)`：添加新规则
- `delete_rule(rule_name)`：删除指定规则
- `update_rule(rule_name, conditions=None, conclusions=None)`：修改规则
- `print_rules()`：显示所有规则

## 6. 系统架构

### 6.1 类设计

系统采用面向对象的设计方法，主要包含一个`ExpertSystem`类，该类封装了知识库、综合数据库和推理机的功能：

```python
class ExpertSystem:
    def __init__(self):
        # 综合数据库
        self.facts = set()
        # 规则库
        self.rules = rules
    
    # 推理机方法
    def recall(self, fact):
        # ...
    
    def test_if(self, rule):
        # ...
    
    def remember(self, fact):
        # ...
    
    def use_then(self, rule):
        # ...
    
    def try_rule(self, rule):
        # ...
    
    def step_forward(self):
        # ...
    
    def deduce(self):
        # ...
    
    def backward_deduce(self, goal):
        # ...
    
    # 规则库管理方法
    def add_rule(self, rule_name, conditions, conclusions):
        # ...
    
    def delete_rule(self, rule_name):
        # ...
    
    def update_rule(self, rule_name, conditions=None, conclusions=None):
        # ...
    
    def print_rules(self):
        # ...
    
    # 用户交互方法
    def add_fact(self, fact):
        # ...
    
    def get_facts(self):
        # ...
    
    def clear_facts(self):
        # ...
    
    def print_facts(self):
        # ...
    
    def print_animal_facts(self):
        # ...
```

### 6.2 系统流程

系统的主要流程包括：

1. 初始化专家系统
2. 显示欢迎信息和使用说明
3. 进入用户交互循环
4. 根据用户选择执行相应操作：
   - 添加事实
   - 显示所有事实
   - 执行正向推理
   - 执行反向推理
   - 规则库管理
   - 清空事实
   - 退出系统

## 7. 用户界面

系统提供了一个功能完整的命令行界面，用户可以通过输入选项来操作系统：

```
============================================================
欢迎使用动物识别专家系统
============================================================
本系统可以根据动物的特征识别7种动物：豹、虎、长颈鹿、斑马、鸵鸟、企鹅、信天翁

请输入动物的特征，系统将尝试识别动物种类。

可用的特征示例：
- 有毛发: (animal, has, hair)
- 有奶: (animal, has, milk)
...
============================================================

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 
```

### 7.1 规则库管理界面

规则库管理提供了以下子菜单：

```
----------------------------------------
规则库管理
----------------------------------------
1. 显示所有规则
2. 添加新规则
3. 删除规则
4. 修改规则
5. 返回主菜单
----------------------------------------
请输入操作 (1-5): 
```

### 7.2 输入处理

系统提供了友好的输入格式，用户可以使用自然语言输入动物特征，例如：

```
has hair  # 动物有毛发
can fly   # 动物会飞
eats meat # 动物吃肉
```

系统会自动将这些输入转换为标准的事实格式：

```python
('animal', 'has', 'hair')
('animal', 'can', 'fly')
('animal', 'eats', 'meat')
```

### 7.3 输出显示

系统的输出包括：

- 添加事实的结果
- 当前综合数据库中的所有事实
- 推理过程中应用的规则和推导出的结论
- 最终的推理结果（识别出的动物种类）
- 反向推理过程的详细信息
- 规则库管理操作的结果

## 8. 测试示例

### 8.1 示例1：识别豹 - 正向推理

输入：
```
请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 1

请输入动物特征（格式示例：has hair 或 can fly）：
特征: has hair
已添加事实: ('animal', 'has', 'hair')

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 1

请输入动物特征（格式示例：has hair 或 can fly）：
特征: eats meat
已添加事实: ('animal', 'eats', 'meat')

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 1

请输入动物特征（格式示例：has hair 或 can fly）：
特征: has tawny color
已添加事实: ('animal', 'has', 'tawny color')

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 1

请输入动物特征（格式示例：has hair 或 can fly）：
特征: has dark spots
已添加事实: ('animal', 'has', 'dark spots')

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 3

开始推理...
规则 R1 推导出: ('animal', 'is', 'mammal')
规则 R5 推导出: ('animal', 'is', 'carnivore')
规则 R9 推导出: ('animal', 'is', 'cheetah')

推理完成！

推理结果:
animal is mammal
animal is carnivore
animal is cheetah

结论: 该动物是 cheetah
```

### 8.2 示例2：验证动物是否为哺乳动物 - 反向推理

输入：
```
请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 1

请输入动物特征（格式示例：has hair 或 can fly）：
特征: has hair
已添加事实: ('animal', 'has', 'hair')

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 4

请输入要验证的动物类型 (如: mammal, bird, cheetah): mammal

开始反向推理目标: ('animal', 'is', 'mammal')
尝试使用规则 R1 推导目标 ('animal', 'is', 'mammal')

开始反向推理目标: ('animal', 'has', 'hair')
目标 ('animal', 'has', 'hair') 已在事实库中
规则 R1 验证成功，目标 ('animal', 'is', 'mammal') 成立

反向推理结果: 该动物是 mammal
```

### 8.3 示例3：添加新规则 - 规则库管理

输入：
```
请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 5

----------------------------------------
规则库管理
----------------------------------------
1. 显示所有规则
2. 添加新规则
3. 删除规则
4. 修改规则
5. 返回主菜单
----------------------------------------
请输入操作 (1-5): 2

请输入规则名 (如: R16): R16

请输入条件 (格式: relation attribute，如: has hair，按q结束): has fur
请输入条件 (格式: relation attribute，如: has hair，按q结束): q

请输入结论 (格式: relation attribute，如: is mammal，按q结束): is mammal
请输入结论 (格式: relation attribute，如: is mammal，按q结束): q

规则 R16 添加成功
```

## 9. 总结

本设计实现了一个功能完整的动物识别专家系统，具有以下特点：

1. **基于产生式系统**：严格按照产生式系统的三要素（知识库、综合数据库、推理机）设计和实现
2. **完整的推理能力**：实现了正向推理和反向推理两种推理方式
3. **灵活的规则库管理**：允许用户动态地添加、删除和修改规则
4. **友好的用户界面**：提供了功能完整的命令行界面，支持自然语言输入
5. **完整的推理过程**：显示推理过程中应用的规则和推导出的结论
6. **可扩展性**：系统设计具有良好的可扩展性，可以方便地添加新的规则和动物种类

这个专家系统不仅实现了基本的动物识别功能，还展示了产生式系统的工作原理和推理方法，是一个很好的人工智能教学示例。

## 10. 使用方法

### 运行系统

```bash
python animal_expert_system.py
```

### 主要操作菜单

```
============================================================
欢迎使用动物识别专家系统
============================================================
本系统可以根据动物的特征识别7种动物：豹、虎、长颈鹿、斑马、鸵鸟、企鹅、信天翁

请输入动物的特征，系统将尝试识别动物种类。

可用的特征示例：
- 有毛发: (animal, has, hair)
- 有奶: (animal, has, milk)
...
============================================================

请选择操作：
1. 添加事实
2. 显示所有事实
3. 正向推理
4. 反向推理
5. 规则库管理
6. 清空事实
7. 退出系统
请输入选项 (1-7): 
```

### 规则库管理菜单

```
----------------------------------------
规则库管理
----------------------------------------
1. 显示所有规则
2. 添加新规则
3. 删除规则
4. 修改规则
5. 返回主菜单
----------------------------------------
请输入操作 (1-5): 
```

## 11. 示例演示

### 示例1：正向推理识别豹

**操作步骤**：
1. 选择"1. 添加事实"
2. 依次输入特征：
   - `has hair`
   - `eats meat`
   - `has tawny color`
   - `has dark spots`
3. 选择"3. 正向推理"

**推理过程**：
```
开始推理...
规则 R1 推导出: ('animal', 'is', 'mammal')
规则 R5 推导出: ('animal', 'is', 'carnivore')
规则 R9 推导出: ('animal', 'is', 'cheetah')

推理完成！

推理结果:
animal is mammal
animal is carnivore
animal is cheetah

结论: 该动物是 cheetah
```

### 示例2：反向推理验证是否为哺乳动物

**操作步骤**：
1. 选择"1. 添加事实"，输入 `has hair`
2. 选择"4. 反向推理"
3. 输入目标动物类型 `mammal`

**推理过程**：
```
开始反向推理目标: ('animal', 'is', 'mammal')
尝试使用规则 R1 推导目标 ('animal', 'is', 'mammal')

开始反向推理目标: ('animal', 'has', 'hair')
目标 ('animal', 'has', 'hair') 已在事实库中
规则 R1 验证成功，目标 ('animal', 'is', 'mammal') 成立

反向推理结果: 该动物是 mammal
```

## 12. 文件结构

```
d:\github\zhuanjiaxitong/
├── animal_expert_system.py    # 主程序文件
├── design_document.md         # 设计文档
├── test_forward_reasoning.py  # 正向推理测试脚本
└── README.md                  # 项目说明文档
```

## 13. 开发说明

### 技术栈
- **编程语言**：Python 3
- **开发环境**：Windows/Linux/Mac
- **依赖**：无外部依赖，使用标准库

### 系统架构

```
ExpertSystem 类
├── 知识库管理方法
│   ├── add_rule()
│   ├── delete_rule()
│   ├── update_rule()
│   └── print_rules()
├── 综合数据库方法
│   ├── recall()
│   ├── remember()
│   ├── get_facts()
│   └── clear_facts()
├── 推理机方法
│   ├── test_if()
│   ├── use_then()
│   ├── try_rule()
│   ├── step_forward()
│   ├── deduce()
│   └── backward_deduce()
└── 用户交互方法
    ├── add_fact()
    ├── print_facts()
    └── print_animal_facts()
```

### 验证结果

通过 `test_forward_reasoning.py` 测试脚本验证，可满足函数功能实现，能够正确识别动物种类。

## 14. 运行测试

```bash
python test_forward_reasoning.py
```

## 15. 注意事项

1. 系统使用英文单词输入动物特征，如 `has hair` 而非中文
2. 支持的特征关系包括：`has`, `is`, `can`, `cannot`, `eats`, `chews`, `is good at`
3. 规则名必须唯一，添加新规则时需避免重复
4. 系统会自动保存推理过程中的所有事实，可通过"显示所有事实"查看

## 15. 未来改进方向

1. **添加图形用户界面**：开发一个图形化界面，提高用户体验
2. **支持模糊推理**：引入模糊逻辑，处理不确定性信息
3. **增强自然语言处理**：提高系统对自然语言输入的理解能力
4. **添加解释功能**：提供推理过程的解释，增加系统的透明度
5. **支持多种推理策略**：实现更多的推理策略，如混合推理、冲突消解策略等
6. **规则库持久化**：将规则库保存到文件中，支持系统重启后规则库的恢复
7. **冲突检测与解决**：添加规则冲突检测功能，帮助用户管理规则库

## 16. 扩展功能

系统设计考虑了可扩展性：
- 支持添加新的动物种类
- 可以扩展规则库以包含更多特征
- 推理机算法可适应更复杂的规则结构
- 支持自定义事实和规则的表示方式