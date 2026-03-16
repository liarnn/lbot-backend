create database lbot;
CREATE TABLE `system_config` (
                                 `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键',
                                 `username` VARCHAR(50) NOT NULL COMMENT '管理员用户名',
                                 `password` VARCHAR(100) NOT NULL COMMENT '加密密码',
                                 `api_key` VARCHAR(100) NOT NULL COMMENT '外部调用密钥',
                                 `remark` VARCHAR(255) DEFAULT NULL COMMENT '备注',
                                 `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
                                 `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                                 PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='系统配置表';
CREATE TABLE `model` (
                         `id` INT NOT NULL AUTO_INCREMENT COMMENT '模型ID',
                         `model_name` VARCHAR(100) NOT NULL COMMENT '模型名称',
                         `model_type` VARCHAR(20) NOT NULL COMMENT '模型类型: llm/embedding',
                         `base_url` VARCHAR(255) DEFAULT NULL COMMENT '接口地址',
                         `api_key` VARCHAR(255) DEFAULT NULL COMMENT '密钥',
                         `prompt` TEXT DEFAULT NULL COMMENT '系统提示词',
                         `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
                         `update_time` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                         PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='模型配置表';
CREATE TABLE `document` (
                            `doc_id` VARCHAR(64) NOT NULL COMMENT '文档唯一ID',
                            `filename` VARCHAR(255) NOT NULL COMMENT '原文件名',
                            `file_path` VARCHAR(255) NOT NULL COMMENT '本地存储路径',
                            `file_size` BIGINT DEFAULT 0 COMMENT '文件大小字节',
                            `status` TINYINT DEFAULT 1 COMMENT '1正常 0已删除',
                            `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
                            PRIMARY KEY (`doc_id`),
                            KEY `idx_create_time` (`create_time`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='文档表';
CREATE TABLE `document_chunk` (
                                  `id` BIGINT NOT NULL AUTO_INCREMENT COMMENT '切片ID',
                                  `doc_id` VARCHAR(64) NOT NULL COMMENT '所属文档ID',
                                  `chunk_index` INT NOT NULL COMMENT '切片序号',
                                  `content` TEXT NOT NULL COMMENT '切片原文',
                                  `vector_id` VARCHAR(100) DEFAULT NULL COMMENT '向量库ID',
                                  `create_time` DATETIME DEFAULT CURRENT_TIMESTAMP,
                                  PRIMARY KEY (`id`),
                                  KEY `idx_doc_id` (`doc_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='切片向量表';