/*
 Navicat Premium Dump SQL

 Source Server         : sheng
 Source Server Type    : MySQL
 Source Server Version : 80043 (8.0.43)
 Source Host           : localhost:3306
 Source Schema         : bookshop

 Target Server Type    : MySQL
 Target Server Version : 80043 (8.0.43)
 File Encoding         : 65001

 Date: 26/06/2026 14:50:05
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for auth_group
-- ----------------------------
DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE `auth_group`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `name`(`name` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_group
-- ----------------------------

-- ----------------------------
-- Table structure for auth_group_permissions
-- ----------------------------
DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE `auth_group_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_group_permissions_group_id_permission_id_0cd325b0_uniq`(`group_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_group_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for auth_permission
-- ----------------------------
DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE `auth_permission`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `auth_permission_content_type_id_codename_01ab375a_uniq`(`content_type_id` ASC, `codename` ASC) USING BTREE,
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 69 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of auth_permission
-- ----------------------------
INSERT INTO `auth_permission` VALUES (1, 'Can add log entry', 1, 'add_logentry');
INSERT INTO `auth_permission` VALUES (2, 'Can change log entry', 1, 'change_logentry');
INSERT INTO `auth_permission` VALUES (3, 'Can delete log entry', 1, 'delete_logentry');
INSERT INTO `auth_permission` VALUES (4, 'Can view log entry', 1, 'view_logentry');
INSERT INTO `auth_permission` VALUES (5, 'Can add permission', 2, 'add_permission');
INSERT INTO `auth_permission` VALUES (6, 'Can change permission', 2, 'change_permission');
INSERT INTO `auth_permission` VALUES (7, 'Can delete permission', 2, 'delete_permission');
INSERT INTO `auth_permission` VALUES (8, 'Can view permission', 2, 'view_permission');
INSERT INTO `auth_permission` VALUES (9, 'Can add group', 3, 'add_group');
INSERT INTO `auth_permission` VALUES (10, 'Can change group', 3, 'change_group');
INSERT INTO `auth_permission` VALUES (11, 'Can delete group', 3, 'delete_group');
INSERT INTO `auth_permission` VALUES (12, 'Can view group', 3, 'view_group');
INSERT INTO `auth_permission` VALUES (13, 'Can add content type', 4, 'add_contenttype');
INSERT INTO `auth_permission` VALUES (14, 'Can change content type', 4, 'change_contenttype');
INSERT INTO `auth_permission` VALUES (15, 'Can delete content type', 4, 'delete_contenttype');
INSERT INTO `auth_permission` VALUES (16, 'Can view content type', 4, 'view_contenttype');
INSERT INTO `auth_permission` VALUES (17, 'Can add session', 5, 'add_session');
INSERT INTO `auth_permission` VALUES (18, 'Can change session', 5, 'change_session');
INSERT INTO `auth_permission` VALUES (19, 'Can delete session', 5, 'delete_session');
INSERT INTO `auth_permission` VALUES (20, 'Can view session', 5, 'view_session');
INSERT INTO `auth_permission` VALUES (21, 'Can add book category', 6, 'add_bookcategory');
INSERT INTO `auth_permission` VALUES (22, 'Can change book category', 6, 'change_bookcategory');
INSERT INTO `auth_permission` VALUES (23, 'Can delete book category', 6, 'delete_bookcategory');
INSERT INTO `auth_permission` VALUES (24, 'Can view book category', 6, 'view_bookcategory');
INSERT INTO `auth_permission` VALUES (25, 'Can add user', 7, 'add_user');
INSERT INTO `auth_permission` VALUES (26, 'Can change user', 7, 'change_user');
INSERT INTO `auth_permission` VALUES (27, 'Can delete user', 7, 'delete_user');
INSERT INTO `auth_permission` VALUES (28, 'Can view user', 7, 'view_user');
INSERT INTO `auth_permission` VALUES (29, 'Can add book', 8, 'add_book');
INSERT INTO `auth_permission` VALUES (30, 'Can change book', 8, 'change_book');
INSERT INTO `auth_permission` VALUES (31, 'Can delete book', 8, 'delete_book');
INSERT INTO `auth_permission` VALUES (32, 'Can view book', 8, 'view_book');
INSERT INTO `auth_permission` VALUES (33, 'Can add cart', 9, 'add_cart');
INSERT INTO `auth_permission` VALUES (34, 'Can change cart', 9, 'change_cart');
INSERT INTO `auth_permission` VALUES (35, 'Can delete cart', 9, 'delete_cart');
INSERT INTO `auth_permission` VALUES (36, 'Can view cart', 9, 'view_cart');
INSERT INTO `auth_permission` VALUES (37, 'Can add order', 10, 'add_order');
INSERT INTO `auth_permission` VALUES (38, 'Can change order', 10, 'change_order');
INSERT INTO `auth_permission` VALUES (39, 'Can delete order', 10, 'delete_order');
INSERT INTO `auth_permission` VALUES (40, 'Can view order', 10, 'view_order');
INSERT INTO `auth_permission` VALUES (41, 'Can add after sale', 11, 'add_aftersale');
INSERT INTO `auth_permission` VALUES (42, 'Can change after sale', 11, 'change_aftersale');
INSERT INTO `auth_permission` VALUES (43, 'Can delete after sale', 11, 'delete_aftersale');
INSERT INTO `auth_permission` VALUES (44, 'Can view after sale', 11, 'view_aftersale');
INSERT INTO `auth_permission` VALUES (45, 'Can add order item', 12, 'add_orderitem');
INSERT INTO `auth_permission` VALUES (46, 'Can change order item', 12, 'change_orderitem');
INSERT INTO `auth_permission` VALUES (47, 'Can delete order item', 12, 'delete_orderitem');
INSERT INTO `auth_permission` VALUES (48, 'Can view order item', 12, 'view_orderitem');
INSERT INTO `auth_permission` VALUES (49, 'Can add 系统配置', 13, 'add_systemconfig');
INSERT INTO `auth_permission` VALUES (50, 'Can change 系统配置', 13, 'change_systemconfig');
INSERT INTO `auth_permission` VALUES (51, 'Can delete 系统配置', 13, 'delete_systemconfig');
INSERT INTO `auth_permission` VALUES (52, 'Can view 系统配置', 13, 'view_systemconfig');
INSERT INTO `auth_permission` VALUES (53, 'Can add 书籍评价', 14, 'add_bookreview');
INSERT INTO `auth_permission` VALUES (54, 'Can change 书籍评价', 14, 'change_bookreview');
INSERT INTO `auth_permission` VALUES (55, 'Can delete 书籍评价', 14, 'delete_bookreview');
INSERT INTO `auth_permission` VALUES (56, 'Can view 书籍评价', 14, 'view_bookreview');
INSERT INTO `auth_permission` VALUES (57, 'Can add 库存预警记录', 15, 'add_stockwarninglog');
INSERT INTO `auth_permission` VALUES (58, 'Can change 库存预警记录', 15, 'change_stockwarninglog');
INSERT INTO `auth_permission` VALUES (59, 'Can delete 库存预警记录', 15, 'delete_stockwarninglog');
INSERT INTO `auth_permission` VALUES (60, 'Can view 库存预警记录', 15, 'view_stockwarninglog');
INSERT INTO `auth_permission` VALUES (61, 'Can add 书籍收藏', 16, 'add_bookfavorite');
INSERT INTO `auth_permission` VALUES (62, 'Can change 书籍收藏', 16, 'change_bookfavorite');
INSERT INTO `auth_permission` VALUES (63, 'Can delete 书籍收藏', 16, 'delete_bookfavorite');
INSERT INTO `auth_permission` VALUES (64, 'Can view 书籍收藏', 16, 'view_bookfavorite');
INSERT INTO `auth_permission` VALUES (65, 'Can add 用户行为', 17, 'add_userbehavior');
INSERT INTO `auth_permission` VALUES (66, 'Can change 用户行为', 17, 'change_userbehavior');
INSERT INTO `auth_permission` VALUES (67, 'Can delete 用户行为', 17, 'delete_userbehavior');
INSERT INTO `auth_permission` VALUES (68, 'Can view 用户行为', 17, 'view_userbehavior');

-- ----------------------------
-- Table structure for books_aftersale
-- ----------------------------
DROP TABLE IF EXISTS `books_aftersale`;
CREATE TABLE `books_aftersale`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `sale_type` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `user_id` bigint NOT NULL,
  `order_id` bigint NOT NULL,
  `handle_remark` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `handle_time` datetime(6) NULL DEFAULT NULL,
  `order_item_id` bigint NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `books_aftersale_user_id_f6f5fdab_fk_books_user_id`(`user_id` ASC) USING BTREE,
  INDEX `books_aftersale_order_id_58dd8b04_fk_books_order_id`(`order_id` ASC) USING BTREE,
  INDEX `books_aftersale_order_item_id_a138124e_fk_books_orderitem_id`(`order_item_id` ASC) USING BTREE,
  CONSTRAINT `books_aftersale_order_id_58dd8b04_fk_books_order_id` FOREIGN KEY (`order_id`) REFERENCES `books_order` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_aftersale_order_item_id_a138124e_fk_books_orderitem_id` FOREIGN KEY (`order_item_id`) REFERENCES `books_orderitem` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_aftersale_user_id_f6f5fdab_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_aftersale
-- ----------------------------

-- ----------------------------
-- Table structure for books_book
-- ----------------------------
DROP TABLE IF EXISTS `books_book`;
CREATE TABLE `books_book`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `price` decimal(10, 2) NOT NULL,
  `stock` int NOT NULL,
  `cover` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `discount` double NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `category_id` bigint NOT NULL,
  `author` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `click_count` int NOT NULL,
  `description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `isbn` varchar(13) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `original_price` decimal(10, 2) NULL DEFAULT NULL,
  `pages` int NULL DEFAULT NULL,
  `publish_date` date NULL DEFAULT NULL,
  `publisher` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `sales_count` int NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `warning_stock` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `books_book_category_id_406d8649_fk_books_bookcategory_id`(`category_id` ASC) USING BTREE,
  CONSTRAINT `books_book_category_id_406d8649_fk_books_bookcategory_id` FOREIGN KEY (`category_id`) REFERENCES `books_bookcategory` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 14 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_book
-- ----------------------------
INSERT INTO `books_book` VALUES (1, 'Django Web开发实战', 89.00, 50, 'django.jpg', 0.85, '2026-06-25 09:36:41.146091', 2, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (2, 'Python编程：从入门到实践', 79.00, 78, 'python.jpg', 0.9, '2026-06-25 09:36:41.149093', 2, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (3, 'JavaScript高级程序设计', 99.00, 36, 'js.jpg', 0.8, '2026-06-25 09:36:41.152092', 2, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (4, '三体：黑暗森林', 45.00, 118, 'santi.jpg', 0.8, '2026-06-25 09:36:41.154093', 1, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (5, '百年孤独', 55.00, 90, '100years.jpg', 0.85, '2026-06-25 09:36:41.157094', 1, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (6, '活着', 35.00, 150, 'alive.jpg', 0.7, '2026-06-25 09:36:41.160095', 1, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (7, '人类简史', 68.00, 58, 'history.jpg', 1, '2026-06-25 09:36:41.163096', 3, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (8, '心理学与生活', 58.00, 45, 'psychology.jpg', 0.88, '2026-06-25 09:36:41.166096', 4, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (9, '富爸爸穷爸爸', 39.00, 70, 'richdad.jpg', 0.75, '2026-06-25 09:36:41.169097', 5, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (10, '设计中的设计', 88.00, 30, 'design.jpg', 0.9, '2026-06-25 09:36:41.172096', 6, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (11, '数据结构与算法', 75.00, 55, 'algorithm.jpg', 0.85, '2026-06-25 09:36:41.175097', 2, '', 0, '', 1, '', NULL, NULL, NULL, '', 0, '2026-06-26 04:29:26.732378', 10);
INSERT INTO `books_book` VALUES (12, '解忧杂货店', 42.00, 98, 'mystery.jpg', 0.8, '2026-06-25 09:36:41.178098', 1, '', 0, '', 1, '', NULL, NULL, NULL, '', 1, '2026-06-26 05:08:32.123234', 10);
INSERT INTO `books_book` VALUES (13, '我的奋斗', 50.00, 6, 'wd', 1, '2026-06-25 09:45:30.553202', 1, '', 0, '', 1, '', NULL, NULL, NULL, '', 1, '2026-06-26 06:35:21.973156', 10);

-- ----------------------------
-- Table structure for books_bookcategory
-- ----------------------------
DROP TABLE IF EXISTS `books_bookcategory`;
CREATE TABLE `books_bookcategory`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `icon` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `sort_order` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_bookcategory
-- ----------------------------
INSERT INTO `books_bookcategory` VALUES (1, '文学小说', '', 0);
INSERT INTO `books_bookcategory` VALUES (2, '科技编程', '', 0);
INSERT INTO `books_bookcategory` VALUES (3, '历史传记', '', 0);
INSERT INTO `books_bookcategory` VALUES (4, '心理学', '', 0);
INSERT INTO `books_bookcategory` VALUES (5, '经济管理', '', 0);
INSERT INTO `books_bookcategory` VALUES (6, '艺术设计', '', 0);
INSERT INTO `books_bookcategory` VALUES (7, '教育考试', '', 0);
INSERT INTO `books_bookcategory` VALUES (8, '生活百科', '', 0);

-- ----------------------------
-- Table structure for books_bookfavorite
-- ----------------------------
DROP TABLE IF EXISTS `books_bookfavorite`;
CREATE TABLE `books_bookfavorite`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `create_time` datetime(6) NOT NULL,
  `book_id` bigint NOT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `books_bookfavorite_user_id_book_id_9ea8076d_uniq`(`user_id` ASC, `book_id` ASC) USING BTREE,
  INDEX `books_bookfavorite_book_id_e51f6f42_fk_books_book_id`(`book_id` ASC) USING BTREE,
  CONSTRAINT `books_bookfavorite_book_id_e51f6f42_fk_books_book_id` FOREIGN KEY (`book_id`) REFERENCES `books_book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_bookfavorite_user_id_09e8937d_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_bookfavorite
-- ----------------------------

-- ----------------------------
-- Table structure for books_bookreview
-- ----------------------------
DROP TABLE IF EXISTS `books_bookreview`;
CREATE TABLE `books_bookreview`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `rating` int NOT NULL,
  `content` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `images` json NOT NULL,
  `is_anonymous` tinyint(1) NOT NULL,
  `like_count` int NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `update_time` datetime(6) NOT NULL,
  `is_show` tinyint(1) NOT NULL,
  `book_id` bigint NOT NULL,
  `order_id` bigint NULL DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `books_bookreview_book_id_9c5fb3f1_fk_books_book_id`(`book_id` ASC) USING BTREE,
  INDEX `books_bookreview_order_id_fbcd9ce6_fk_books_order_id`(`order_id` ASC) USING BTREE,
  INDEX `books_bookreview_user_id_a5746a0f_fk_books_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `books_bookreview_book_id_9c5fb3f1_fk_books_book_id` FOREIGN KEY (`book_id`) REFERENCES `books_book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_bookreview_order_id_fbcd9ce6_fk_books_order_id` FOREIGN KEY (`order_id`) REFERENCES `books_order` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_bookreview_user_id_a5746a0f_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_bookreview
-- ----------------------------

-- ----------------------------
-- Table structure for books_cart
-- ----------------------------
DROP TABLE IF EXISTS `books_cart`;
CREATE TABLE `books_cart`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `num` int NOT NULL,
  `book_id` bigint NOT NULL,
  `user_id` bigint NOT NULL,
  `add_time` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `books_cart_user_id_book_id_9a65e5b5_uniq`(`user_id` ASC, `book_id` ASC) USING BTREE,
  INDEX `books_cart_book_id_fa71fc11_fk_books_book_id`(`book_id` ASC) USING BTREE,
  CONSTRAINT `books_cart_book_id_fa71fc11_fk_books_book_id` FOREIGN KEY (`book_id`) REFERENCES `books_book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_cart_user_id_571ec765_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 10 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_cart
-- ----------------------------

-- ----------------------------
-- Table structure for books_order
-- ----------------------------
DROP TABLE IF EXISTS `books_order`;
CREATE TABLE `books_order`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `order_no` varchar(30) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `total_price` decimal(10, 2) NOT NULL,
  `address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `phone` varchar(11) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `status` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `user_id` bigint NOT NULL,
  `complete_time` datetime(6) NULL DEFAULT NULL,
  `pay_time` datetime(6) NULL DEFAULT NULL,
  `ship_time` datetime(6) NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `order_no`(`order_no` ASC) USING BTREE,
  INDEX `books_order_user_id_d6258a42_fk_books_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `books_order_user_id_d6258a42_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 5 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_order
-- ----------------------------
INSERT INTO `books_order` VALUES (1, 'ORD20260625094845277', 294.40, '搜索【', 'yyuy', '待发货', '2026-06-25 09:48:45.687932', 1, NULL, NULL, NULL);
INSERT INTO `books_order` VALUES (2, 'ORD20260625101535456', 372.60, 'pop', '19317244324', '待发货', '2026-06-25 10:15:35.834237', 1, NULL, NULL, NULL);
INSERT INTO `books_order` VALUES (3, 'ORD20260626050832130', 67.20, '请填写收货地址', '请填写联系电话', '待付款', '2026-06-26 05:08:32.121233', 1, NULL, NULL, NULL);
INSERT INTO `books_order` VALUES (4, 'ORD20260626063521657', 200.00, 'sshy', '411', '待付款', '2026-06-26 06:35:21.972156', 1, NULL, NULL, NULL);

-- ----------------------------
-- Table structure for books_orderitem
-- ----------------------------
DROP TABLE IF EXISTS `books_orderitem`;
CREATE TABLE `books_orderitem`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `book_name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `price` decimal(10, 2) NOT NULL,
  `num` int NOT NULL,
  `order_id` bigint NOT NULL,
  `book_id` bigint NULL DEFAULT NULL,
  `cover` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `books_orderitem_order_id_dfd54c60_fk_books_order_id`(`order_id` ASC) USING BTREE,
  INDEX `books_orderitem_book_id_64aa8f72_fk_books_book_id`(`book_id` ASC) USING BTREE,
  CONSTRAINT `books_orderitem_book_id_64aa8f72_fk_books_book_id` FOREIGN KEY (`book_id`) REFERENCES `books_book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_orderitem_order_id_dfd54c60_fk_books_order_id` FOREIGN KEY (`order_id`) REFERENCES `books_order` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 8 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_orderitem
-- ----------------------------
INSERT INTO `books_orderitem` VALUES (6, '解忧杂货店', 33.60, 2, 3, 12, 'mystery.jpg');
INSERT INTO `books_orderitem` VALUES (7, '我的奋斗', 50.00, 4, 4, 13, 'wd');

-- ----------------------------
-- Table structure for books_stockwarninglog
-- ----------------------------
DROP TABLE IF EXISTS `books_stockwarninglog`;
CREATE TABLE `books_stockwarninglog`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `stock_before` int NOT NULL,
  `stock_after` int NOT NULL,
  `warning_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_handled` tinyint(1) NOT NULL,
  `handle_time` datetime(6) NULL DEFAULT NULL,
  `handle_remark` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `book_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `books_stockwarninglog_book_id_2de36004_fk_books_book_id`(`book_id` ASC) USING BTREE,
  CONSTRAINT `books_stockwarninglog_book_id_2de36004_fk_books_book_id` FOREIGN KEY (`book_id`) REFERENCES `books_book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_stockwarninglog
-- ----------------------------

-- ----------------------------
-- Table structure for books_systemconfig
-- ----------------------------
DROP TABLE IF EXISTS `books_systemconfig`;
CREATE TABLE `books_systemconfig`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `key` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `value` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `config_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `description` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `update_time` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `key`(`key` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_systemconfig
-- ----------------------------

-- ----------------------------
-- Table structure for books_user
-- ----------------------------
DROP TABLE IF EXISTS `books_user`;
CREATE TABLE `books_user`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `password` varchar(128) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_login` datetime(6) NULL DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `first_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `last_name` varchar(150) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `email` varchar(254) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  `phone` varchar(11) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `address` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `avatar` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `username`(`username` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 8 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_user
-- ----------------------------
INSERT INTO `books_user` VALUES (1, 'pbkdf2_sha256$1000000$IO9fl5C8GGk9zwx6vfTmwR$fwxaNLOluEVI94A+p965rKxIpmzXGbhZnjLgIcm5+fI=', '2026-06-26 04:38:32.013037', 1, 'liang', '', '', 'liang@qq.com', 1, 1, '2026-06-25 09:13:11.232007', '', '', NULL);
INSERT INTO `books_user` VALUES (2, 'pbkdf2_sha256$1000000$WXW0xQNqu4uKRdqkzR0eIk$IPlqzBAWSVohq+fuhYxg4MKnTZ04VP8U477MIKSdRcc=', NULL, 0, 'testuser1', '', '', '', 0, 1, '2026-06-25 09:36:41.371147', '13800138001', '', NULL);
INSERT INTO `books_user` VALUES (3, 'pbkdf2_sha256$1000000$8tN6WZgHRgjsqh6malb6XW$7Gx2Jspu2695wZOFJRHmVo+ganwKYIX7NCY97v150oA=', NULL, 0, 'testuser2', '', '', '', 0, 1, '2026-06-25 09:36:41.560193', '13800138002', '', NULL);
INSERT INTO `books_user` VALUES (4, 'pbkdf2_sha256$1000000$0u0whRlwONKHJs47omWiqz$CYutAg5+Uu76SKP9AQPxIz7bVkV/zv/kZja6YofvvKw=', NULL, 0, 'zhangsan', '', '', '', 0, 1, '2026-06-25 09:36:41.766094', '13800138003', '', NULL);
INSERT INTO `books_user` VALUES (5, 'pbkdf2_sha256$1000000$nQPJXbl28twjZRz2B5ugSY$znovLk5bPg/ZFK3fcme/coUOZv572m/jefpuUl0GZxo=', NULL, 0, 'lisi', '', '', '', 0, 1, '2026-06-25 09:36:41.969142', '13800138004', '', NULL);
INSERT INTO `books_user` VALUES (6, 'pbkdf2_sha256$1000000$HF7RSgMBnbz9olmL4Qegf4$J2bCLMYCRnX5/v0xlIdZMxrMflDflCLaV/uu+HyWdfg=', '2026-06-25 09:40:26.882851', 0, '23460133', '', '', '', 0, 1, '2026-06-25 09:40:16.722798', '19317244324', '', NULL);
INSERT INTO `books_user` VALUES (7, 'pbkdf2_sha256$1000000$ftTILKUJv9ZVsEMB7ikZYD$tGE/t5ei4YEh/ejZvCvP6c5t/ujLBgSx9IuzYxVN1IQ=', NULL, 1, 'liang@qq.com', '', '', 'liang@qq.com', 1, 1, '2026-06-26 04:30:22.775259', '', '', '');

-- ----------------------------
-- Table structure for books_user_groups
-- ----------------------------
DROP TABLE IF EXISTS `books_user_groups`;
CREATE TABLE `books_user_groups`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `books_user_groups_user_id_group_id_2326f030_uniq`(`user_id` ASC, `group_id` ASC) USING BTREE,
  INDEX `books_user_groups_group_id_9a20f01a_fk_auth_group_id`(`group_id` ASC) USING BTREE,
  CONSTRAINT `books_user_groups_group_id_9a20f01a_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_user_groups_user_id_859b442f_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_user_groups
-- ----------------------------

-- ----------------------------
-- Table structure for books_user_user_permissions
-- ----------------------------
DROP TABLE IF EXISTS `books_user_user_permissions`;
CREATE TABLE `books_user_user_permissions`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` bigint NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `books_user_user_permissions_user_id_permission_id_9af4fc60_uniq`(`user_id` ASC, `permission_id` ASC) USING BTREE,
  INDEX `books_user_user_perm_permission_id_95b62cb2_fk_auth_perm`(`permission_id` ASC) USING BTREE,
  CONSTRAINT `books_user_user_perm_permission_id_95b62cb2_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_user_user_permissions_user_id_2d867b4d_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_user_user_permissions
-- ----------------------------

-- ----------------------------
-- Table structure for books_userbehavior
-- ----------------------------
DROP TABLE IF EXISTS `books_userbehavior`;
CREATE TABLE `books_userbehavior`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `behavior_type` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `create_time` datetime(6) NOT NULL,
  `session_id` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `ip_address` char(39) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL,
  `book_id` bigint NOT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `books_userbehavior_book_id_0fe6a6e4_fk_books_book_id`(`book_id` ASC) USING BTREE,
  INDEX `books_userb_user_id_475d59_idx`(`user_id` ASC, `book_id` ASC, `behavior_type` ASC) USING BTREE,
  INDEX `books_userb_create__330ff7_idx`(`create_time` ASC) USING BTREE,
  CONSTRAINT `books_userbehavior_book_id_0fe6a6e4_fk_books_book_id` FOREIGN KEY (`book_id`) REFERENCES `books_book` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `books_userbehavior_user_id_5cd6146c_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT
) ENGINE = InnoDB AUTO_INCREMENT = 10 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of books_userbehavior
-- ----------------------------
INSERT INTO `books_userbehavior` VALUES (1, 'view', '2026-06-26 04:47:53.709285', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 13, 1);
INSERT INTO `books_userbehavior` VALUES (2, 'view', '2026-06-26 04:48:39.263109', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 13, 1);
INSERT INTO `books_userbehavior` VALUES (3, 'view', '2026-06-26 04:48:45.725149', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 12, 1);
INSERT INTO `books_userbehavior` VALUES (4, 'view', '2026-06-26 04:48:50.777986', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 4, 1);
INSERT INTO `books_userbehavior` VALUES (5, 'view', '2026-06-26 05:08:27.051743', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 12, 1);
INSERT INTO `books_userbehavior` VALUES (6, 'purchase', '2026-06-26 05:08:32.124234', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 12, 1);
INSERT INTO `books_userbehavior` VALUES (7, 'view', '2026-06-26 06:34:47.449320', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 13, 1);
INSERT INTO `books_userbehavior` VALUES (8, 'add_cart', '2026-06-26 06:35:02.690646', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 13, 1);
INSERT INTO `books_userbehavior` VALUES (9, 'purchase', '2026-06-26 06:35:21.974157', 'pdb4whcxm7gxigq01e10131aztbalprt', '127.0.0.1', 13, 1);

-- ----------------------------
-- Table structure for django_admin_log
-- ----------------------------
DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE `django_admin_log`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL,
  `object_repr` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `content_type_id` int NULL DEFAULT NULL,
  `user_id` bigint NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  INDEX `django_admin_log_content_type_id_c4bce8eb_fk_django_co`(`content_type_id` ASC) USING BTREE,
  INDEX `django_admin_log_user_id_c564eba6_fk_books_user_id`(`user_id` ASC) USING BTREE,
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_books_user_id` FOREIGN KEY (`user_id`) REFERENCES `books_user` (`id`) ON DELETE RESTRICT ON UPDATE RESTRICT,
  CONSTRAINT `django_admin_log_chk_1` CHECK (`action_flag` >= 0)
) ENGINE = InnoDB AUTO_INCREMENT = 7 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_admin_log
-- ----------------------------
INSERT INTO `django_admin_log` VALUES (1, '2026-06-25 09:45:30.554203', '13', '我的奋斗', 1, '[{\"added\": {}}]', 8, 1);
INSERT INTO `django_admin_log` VALUES (2, '2026-06-25 09:49:46.160782', '2', 'OrderItem object (2)', 3, '', 12, 1);
INSERT INTO `django_admin_log` VALUES (3, '2026-06-25 09:49:46.160782', '1', 'OrderItem object (1)', 3, '', 12, 1);
INSERT INTO `django_admin_log` VALUES (4, '2026-06-25 10:16:10.018925', '5', 'OrderItem object (5)', 3, '', 12, 1);
INSERT INTO `django_admin_log` VALUES (5, '2026-06-25 10:16:10.018925', '4', 'OrderItem object (4)', 3, '', 12, 1);
INSERT INTO `django_admin_log` VALUES (6, '2026-06-25 10:16:10.018925', '3', 'OrderItem object (3)', 3, '', 12, 1);

-- ----------------------------
-- Table structure for django_content_type
-- ----------------------------
DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE `django_content_type`  (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `model` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `django_content_type_app_label_model_76bd3d3b_uniq`(`app_label` ASC, `model` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 18 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_content_type
-- ----------------------------
INSERT INTO `django_content_type` VALUES (1, 'admin', 'logentry');
INSERT INTO `django_content_type` VALUES (3, 'auth', 'group');
INSERT INTO `django_content_type` VALUES (2, 'auth', 'permission');
INSERT INTO `django_content_type` VALUES (11, 'books', 'aftersale');
INSERT INTO `django_content_type` VALUES (8, 'books', 'book');
INSERT INTO `django_content_type` VALUES (6, 'books', 'bookcategory');
INSERT INTO `django_content_type` VALUES (16, 'books', 'bookfavorite');
INSERT INTO `django_content_type` VALUES (14, 'books', 'bookreview');
INSERT INTO `django_content_type` VALUES (9, 'books', 'cart');
INSERT INTO `django_content_type` VALUES (10, 'books', 'order');
INSERT INTO `django_content_type` VALUES (12, 'books', 'orderitem');
INSERT INTO `django_content_type` VALUES (15, 'books', 'stockwarninglog');
INSERT INTO `django_content_type` VALUES (13, 'books', 'systemconfig');
INSERT INTO `django_content_type` VALUES (7, 'books', 'user');
INSERT INTO `django_content_type` VALUES (17, 'books', 'userbehavior');
INSERT INTO `django_content_type` VALUES (4, 'contenttypes', 'contenttype');
INSERT INTO `django_content_type` VALUES (5, 'sessions', 'session');

-- ----------------------------
-- Table structure for django_migrations
-- ----------------------------
DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE `django_migrations`  (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `name` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 21 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_migrations
-- ----------------------------
INSERT INTO `django_migrations` VALUES (1, 'contenttypes', '0001_initial', '2026-06-25 09:12:29.475221');
INSERT INTO `django_migrations` VALUES (2, 'contenttypes', '0002_remove_content_type_name', '2026-06-25 09:12:29.520232');
INSERT INTO `django_migrations` VALUES (3, 'auth', '0001_initial', '2026-06-25 09:12:29.646592');
INSERT INTO `django_migrations` VALUES (4, 'auth', '0002_alter_permission_name_max_length', '2026-06-25 09:12:29.676837');
INSERT INTO `django_migrations` VALUES (5, 'auth', '0003_alter_user_email_max_length', '2026-06-25 09:12:29.680838');
INSERT INTO `django_migrations` VALUES (6, 'auth', '0004_alter_user_username_opts', '2026-06-25 09:12:29.684838');
INSERT INTO `django_migrations` VALUES (7, 'auth', '0005_alter_user_last_login_null', '2026-06-25 09:12:29.687840');
INSERT INTO `django_migrations` VALUES (8, 'auth', '0006_require_contenttypes_0002', '2026-06-25 09:12:29.689770');
INSERT INTO `django_migrations` VALUES (9, 'auth', '0007_alter_validators_add_error_messages', '2026-06-25 09:12:29.693773');
INSERT INTO `django_migrations` VALUES (10, 'auth', '0008_alter_user_username_max_length', '2026-06-25 09:12:29.697773');
INSERT INTO `django_migrations` VALUES (11, 'auth', '0009_alter_user_last_name_max_length', '2026-06-25 09:12:29.702775');
INSERT INTO `django_migrations` VALUES (12, 'auth', '0010_alter_group_name_max_length', '2026-06-25 09:12:29.712896');
INSERT INTO `django_migrations` VALUES (13, 'auth', '0011_update_proxy_permissions', '2026-06-25 09:12:29.716897');
INSERT INTO `django_migrations` VALUES (14, 'auth', '0012_alter_user_first_name_max_length', '2026-06-25 09:12:29.720897');
INSERT INTO `django_migrations` VALUES (15, 'books', '0001_initial', '2026-06-25 09:12:30.162024');
INSERT INTO `django_migrations` VALUES (16, 'admin', '0001_initial', '2026-06-25 09:12:30.241161');
INSERT INTO `django_migrations` VALUES (17, 'admin', '0002_logentry_remove_auto_add', '2026-06-25 09:12:30.250164');
INSERT INTO `django_migrations` VALUES (18, 'admin', '0003_logentry_add_action_flag_choices', '2026-06-25 09:12:30.257622');
INSERT INTO `django_migrations` VALUES (19, 'sessions', '0001_initial', '2026-06-25 09:12:30.277791');
INSERT INTO `django_migrations` VALUES (20, 'books', '0002_systemconfig_alter_aftersale_options_and_more', '2026-06-26 04:29:27.346470');

-- ----------------------------
-- Table structure for django_session
-- ----------------------------
DROP TABLE IF EXISTS `django_session`;
CREATE TABLE `django_session`  (
  `session_key` varchar(40) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `session_data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`) USING BTREE,
  INDEX `django_session_expire_date_a5c62663`(`expire_date` ASC) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of django_session
-- ----------------------------
INSERT INTO `django_session` VALUES ('orfr0pq3gafkoaummmn27vqp8rueufbe', '.eJxVjMEOgjAQRP-lZ9O0sLRbj975hma3XSxqIKFwMv67kHDQ48x7M28VaVtL3Koscczqqqy6_HZM6SnTAfKDpvus0zyty8j6UPRJq-7nLK_b6f4dFKplXydA8oMhEzxga8TYPYmgo5QRoTPiYQDXch4QgmusJ7bEAbuuseBYfb7UqjdL:1wcga2:KieYRRxl4F8_ML_tHXbxTaUNYGaa-iF7RL8NQjWx34U', '2026-07-09 09:41:06.022124');
INSERT INTO `django_session` VALUES ('pdb4whcxm7gxigq01e10131aztbalprt', '.eJxVjMEOgjAQRP-lZ9O0sLRbj975hma3XSxqIKFwMv67kHDQ48x7M28VaVtL3Koscczqqqy6_HZM6SnTAfKDpvus0zyty8j6UPRJq-7nLK_b6f4dFKplXydA8oMhEzxga8TYPYmgo5QRoTPiYQDXch4QgmusJ7bEAbuuseBYfb7UqjdL:1wcyKm:8ZC7fNeycMs27fSEO0L3rgT13EWY-IjUj-n6SYIbvDA', '2026-07-10 04:38:32.015038');

SET FOREIGN_KEY_CHECKS = 1;
