import os
import django
import random
import numpy as np
from datetime import datetime, timedelta
from django.db import utils as django_db_utils
from django.db.models import Q

# 设置Django环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learning_behavior.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from datadeal.models import Course, RawData
from users.models import CustomUser

def create_user_groups():
    """创建用户组并设置权限"""
    # 创建或获取学生组
    student_group, created = Group.objects.get_or_create(
        id=1,
        defaults={'name': '学生组'}
    )
    if created:
        print("创建学生组")
        # 为学生组添加基本权限
        student_permissions = Permission.objects.filter(
            codename__in=[
                'view_attendance', 'view_video', 'view_assignment',
                'view_score', 'view_comprehensive', 'view_warningrecord'
            ]
        )
        student_group.permissions.add(*student_permissions)
    
    # 创建或获取教师组
    teacher_group, created = Group.objects.get_or_create(
        id=2,
        defaults={'name': '教师组'}
    )
    if created:
        print("创建教师组")
        # 为教师组添加数据管理和查看权限
        teacher_permissions = Permission.objects.filter(
            codename__startswith='view_'
        )
        teacher_group.permissions.add(*teacher_permissions)
    
    return student_group, teacher_group

def create_test_students(num_students, student_group):
    """创建测试学生账号"""
    departments = ['计算机学院', '数学学院', '外国语学院']
    majors = ['计算机科学与技术', '数学与应用数学', '英语']
    
    for i in range(num_students):
        student_id = f'2023{str(i+1).zfill(4)}'
        username = f'student_{student_id}'
        
        # 随机选择院系和专业
        dept_index = random.randint(0, len(departments)-1)
        
        try:
            student = CustomUser.objects.create_user(
                username=username,
                password='123456',
                role='student',
                student_id=student_id,
                gender=random.choice(['M', 'F']),
                age=random.randint(18, 22),
                grade=str(random.randint(1, 4)),
                department=departments[dept_index],
                major=majors[dept_index],
                is_active=True,
                is_staff=True  # 允许访问admin
            )
            # 添加到学生组
            student.groups.add(student_group)
            print(f"已创建学生账号: {username}")
        except Exception as e:
            print(f"创建学生账号失败: {str(e)}")
            continue

def create_test_teachers(teacher_group):
    """创建测试教师账号"""
    departments = ['计算机学院', '数学学院', '外国语学院']
    
    for i, dept in enumerate(departments):
        teacher_id = f'T2023{str(i+1).zfill(3)}'
        username = f'teacher_{teacher_id}'
        
        try:
            # 检查教师是否已存在
            teacher = CustomUser.objects.filter(
                Q(username=username) | Q(teacher_id=teacher_id)
            ).first()
            
            if teacher:
                # 如果教师已存在，更新信息
                teacher.role = 'teacher'
                teacher.department = dept
                teacher.is_active = True
                teacher.is_staff = True
                teacher.save()
                
                # 确保在教师组中
                if not teacher.groups.filter(id=2).exists():
                    teacher.groups.add(teacher_group)
                
                print(f"更新教师账号: {username}")
            else:
                # 创建新教师账号
                teacher = CustomUser.objects.create_user(
                    username=username,
                    password='123456',
                    role='teacher',
                    teacher_id=teacher_id,
                    gender=random.choice(['M', 'F']),
                    age=random.randint(28, 45),
                    department=dept,
                    title='讲师',
                    is_active=True,
                    is_staff=True
                )
                # 添加到教师组
                teacher.groups.add(teacher_group)
                print(f"创建教师账号: {username}")
                
        except Exception as e:
            print(f"处理教师账号失败: {str(e)}")
            continue

def create_test_courses():
    """创建测试课程"""
    courses = [
        {
            'name': '语文',
            'course_code': 'CH001',
            'credit': 4,
            'semester': '2023-2024-1'
        },
        {
            'name': '数学',
            'course_code': 'MA001',
            'credit': 5,
            'semester': '2023-2024-1'
        },
        {
            'name': '英语',
            'course_code': 'EN001',
            'credit': 4,
            'semester': '2023-2024-1'
        }
    ]
    
    created_courses = []
    for course_data in courses:
        course, created = Course.objects.get_or_create(
            course_code=course_data['course_code'],
            defaults=course_data
        )
        created_courses.append(course)
        print(f"课程 '{course.name}' {'已创建' if created else '已存在'}")
    return created_courses

def generate_normal_distribution_data(mean, std, min_val, max_val, size=1):
    """生成正态分布的数据，并限制在指定范围内"""
    data = np.random.normal(mean, std, size)
    data = np.clip(data, min_val, max_val)
    return float(data[0])

def create_test_raw_data(courses, num_students=50):
    """创建测试原始数据"""
    # 确保有足够的学生
    current_student_count = CustomUser.objects.filter(role='student').count()
    if current_student_count < num_students:
        student_group, _ = Group.objects.get_or_create(id=1, defaults={'name': '学生组'})
        create_test_students(num_students - current_student_count, student_group)
    
    students = CustomUser.objects.filter(role='student')[:num_students]
    
    # 生成数据的日期范围（过去30天）
    end_date = datetime.now().date()
    start_date = end_date - timedelta(days=30)
    
    # 修改课程参数配置
    course_params = {
        '语文': {
            'attendance_rate': 0.92,  # 较高的出勤率
            'video_completion': (0.85, 0.1),  # 较高的视频完成率
            'assignment_submission': 0.95,  # 较高的作业提交率
            'score_mean': 85,  # 较高的平均分
            'score_std': 8,  # 较小的分数波动
            'student_count': num_students,  # 全部学生
            'has_final': True,  # 已考试
            'final_score_mean': 88,  # 期末成绩平均分
            'final_score_std': 7  # 期末成绩标准差
        },
        '数学': {
            'attendance_rate': 0.75,  # 中等出勤率
            'video_completion': (0.65, 0.2),  # 中等视频完成率
            'assignment_submission': 0.8,  # 中等作业提交率
            'score_mean': 72,  # 中等平均分
            'score_std': 15,  # 较大的分数波动
            'student_count': int(num_students * 0.8),  # 80%的学生
            'has_final': True,  # 已考试
            'final_score_mean': 75,  # 期末成绩平均分
            'final_score_std': 12  # 期末成绩标准差
        },
        '英语': {
            'attendance_rate': 0.6,  # 较低的出勤率
            'video_completion': (0.45, 0.25),  # 较低的视频完成率
            'assignment_submission': 0.7,  # 较低的作业提交率
            'score_mean': 65,  # 较低的平均分
            'score_std': 20,  # 较大的分数波动
            'student_count': int(num_students * 0.6),  # 60%的学生
            'has_final': True,  # 修改为已考试
            'final_score_mean': 70,  # 添加期末成绩平均分
            'final_score_std': 15  # 添加期末成绩标准差
        }
    }
    
    # 为每个学生生成数据
    for course in courses:
        params = course_params.get(course.name, {})
        course_students = students[:params.get('student_count', num_students)]
        
        for student in course_students:
            # 确保每个学生至少有一条完整记录
            # 生成一条基准记录（包含所有必要数据）
            base_date = end_date - timedelta(days=random.randint(1, 7))
            
            # 生成基准记录
            try:
                # 基准出勤数据
                is_attended = True
                attendance_time = datetime.combine(base_date, datetime.min.time()) + timedelta(hours=random.randint(8, 16))
                
                # 基准视频学习数据
                video_total_duration = random.randint(1800, 3600)  # 30-60分钟
                video_watched_duration = video_total_duration  # 确保完整观看
                
                # 基准作业数据
                assignment_total_score = 100
                assignment_score = generate_normal_distribution_data(
                    params.get('score_mean', 75),
                    params.get('score_std', 12),
                    60, 100  # 确保及格
                )
                submission_time = datetime.combine(base_date, datetime.min.time()) + timedelta(hours=20)
                
                # 基准成绩数据
                regular_score = generate_normal_distribution_data(
                    params.get('score_mean', 75),
                    params.get('score_std', 12),
                    60, 100  # 确保及格
                )
                
                # 基准期末成绩
                final_score = generate_normal_distribution_data(
                    params.get('final_score_mean', 75),
                    params.get('final_score_std', 10),
                    60, 100  # 确保及格
                )
                
                # 创建基准记录
                RawData.objects.create(
                    student=student,
                    course=course,
                    date=base_date,
                    is_attended=is_attended,
                    attendance_time=attendance_time,
                    video_watched_duration=video_watched_duration,
                    video_total_duration=video_total_duration,
                    assignment_score=assignment_score,
                    assignment_total_score=assignment_total_score,
                    submission_time=submission_time,
                    regular_score=regular_score,
                    final_score=final_score
                )
                
                # 再生成其他随机记录
                for i in range(random.randint(7, 11)):  # 确保总数为8-12条
                    # 生成出勤数据
                    is_attended = random.random() < params.get('attendance_rate', 0.8)
                    attendance_time = datetime.combine(base_date + timedelta(days=random.randint(1, 7)), datetime.min.time()) + timedelta(hours=random.randint(8, 16)) if is_attended else None
                    
                    # 生成视频学习数据
                    video_mean, video_std = params.get('video_completion', (0.7, 0.15))
                    video_total_duration = random.randint(1800, 3600)  # 30-60分钟的视频
                    completion_rate = generate_normal_distribution_data(video_mean, video_std, 0, 1)
                    video_watched_duration = int(completion_rate * video_total_duration)
                    
                    # 生成作业数据
                    assignment_total_score = 100
                    if random.random() < params.get('assignment_submission', 0.85):
                        score_mean = params.get('score_mean', 75)
                        score_std = params.get('score_std', 12)
                        assignment_score = generate_normal_distribution_data(score_mean, score_std, 0, 100)
                        submission_time = datetime.combine(base_date + timedelta(days=random.randint(1, 7)), datetime.min.time()) + timedelta(hours=random.randint(17, 23))
                    else:
                        assignment_score = None
                        submission_time = None
                    
                    # 生成成绩数据
                    regular_score = generate_normal_distribution_data(
                        params.get('score_mean', 75),
                        params.get('score_std', 12),
                        0, 100
                    )
                    
                    # 生成期末成绩
                    if params.get('has_final', False):
                        final_mean = params.get('final_score_mean', 75)
                        final_std = params.get('final_score_std', 10)
                        # 期末成绩与平时成绩有一定相关性
                        adjusted_mean = (final_mean + regular_score) / 2
                        final_score = generate_normal_distribution_data(
                            adjusted_mean,
                            final_std,
                            0, 100
                        )
                    else:
                        final_score = None
                    
                    try:
                        RawData.objects.create(
                            student=student,
                            course=course,
                            date=base_date + timedelta(days=random.randint(1, 7)),
                            is_attended=is_attended,
                            attendance_time=attendance_time,
                            video_watched_duration=video_watched_duration,
                            video_total_duration=video_total_duration,
                            assignment_score=assignment_score,
                            assignment_total_score=assignment_total_score,
                            submission_time=submission_time,
                            regular_score=regular_score,
                            final_score=final_score
                        )
                    except django_db_utils.IntegrityError:
                        continue
                    except Exception as e:
                        print(f"创建记录时出错: {str(e)}")
                        continue
                
            except Exception as e:
                print(f"创建记录时出错: {str(e)}")
                continue
                
        print(f"已为课程 {course.name} 生成测试数据")

def main():
    """主函数"""
    print("开始生成测试数据...")
    
    # 创建用户组
    print("\n1. 创建用户组")
    student_group, teacher_group = create_user_groups()
    
    # 创建教师账号
    print("\n2. 创建测试教师账号")
    create_test_teachers(teacher_group)
    
    # 创建课程
    print("\n3. 创建测试课程")
    courses = create_test_courses()
    
    # 创建原始数据
    print("\n4. 创建测试原始数据")
    create_test_raw_data(courses)
    
    print("\n测试数据生成完成！")

if __name__ == '__main__':
    main() 