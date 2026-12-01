INSERT INTO plantillas (nombre, descripcion, categoria, precio, imagen, estado) VALUES
(
    'Contrato de Arrendamiento de Vivienda',
    'Modelo ajustado a la Ley 820 de 2003 para arrendamiento de vivienda urbana en Colombia, con cláusulas de canon, incremento anual, depósito, servicios públicos y causales de terminación.',
    'Contratos',
    45000,
    'img/plantillas/contrato-arrendamiento-vivienda.svg',
    'activa'
),
(
    'Contrato de Compraventa de Vehículo',
    'Formato completo para transferencia de automotores en Colombia conforme al Código Civil y normas de tránsito, con identificación de las partes, estado del vehículo, precio y saneamiento.',
    'Contratos',
    40000,
    'img/plantillas/contrato-compraventa-vehiculo.svg',
    'activa'
),
(
    'Acción de Tutela por Salud',
    'Escrito constitucional conforme al artículo 86 de la Constitución Política y el Decreto 2591 de 1991 para exigir autorización de citas, medicamentos, procedimientos o tratamientos ante EPS.',
    'Tutelas',
    30000,
    'img/plantillas/accion-tutela-salud.svg',
    'activa'
),
(
    'Contrato de Prestación de Servicios',
    'Contrato civil o comercial para servicios profesionales o independientes en Colombia, detallando objeto, alcance, honorarios, plazo, confidencialidad y autonomía técnica.',
    'Contratos',
    50000,
    'img/plantillas/contrato-prestacion-servicios.svg',
    'activa'
),
(
    'Acción de Tutela por Derecho a la Educación',
    'Acción constitucional diseñada para proteger el acceso, permanencia, matrícula o entrega de certificados académicos frente a instituciones educativas o entidades públicas.',
    'Tutelas',
    30000,
    'img/plantillas/accion-tutela-educacion.svg',
    'activa'
),
(
    'Derecho de Petición General',
    'Solicitud formal en interés particular conforme al artículo 23 de la Constitución Política y la Ley 1755 de 2015, aplicable ante empresas privadas o particulares.',
    'Derechos de petición',
    20000,
    'img/plantillas/derecho-peticion-general.svg',
    'activa'
),
(
    'Derecho de Petición ante Entidad Pública',
    'Petición de información, copias o atención de trámites dirigida a entidades estatales colombianas con fundamento en la Ley 1755 de 2015 y términos legales de respuesta.',
    'Derechos de petición',
    25000,
    'img/plantillas/derecho-peticion-entidad-publica.svg',
    'activa'
),
(
    'Contrato de Trabajo a Término Fijo',
    'Contrato laboral regulado por el Código Sustantivo del Trabajo de Colombia, incluyendo período de prueba, salario, jornada, prestaciones sociales y causales de prórroga o preaviso.',
    'Contratos',
    55000,
    'img/plantillas/contrato-trabajo-termino-fijo.svg',
    'activa'
),
(
    'Autorización de Viaje de Menores',
    'Permiso formal de salida del país para niños, niñas y adolescentes conforme a los requisitos de Migración Colombia, listo para diligenciar y autenticar en notaría.',
    'Otras',
    15000,
    'img/plantillas/autorizacion-viaje-menores.svg',
    'activa'
),
(
    'Poder Especial',
    'Mandato específico para autorizar a un tercero o apoderado a realizar trámites administrativos, bancarios o judiciales determinados dentro del territorio colombiano.',
    'Otras',
    18000,
    'img/plantillas/poder-especial.svg',
    'activa'
);

INSERT INTO usuarios (nombre, correo, contrasena_hash, rol) VALUES
(
    'Administrador Legalis',
    'admin@legalis.com',
    'scrypt:32768:8:1$7MSBuBJad8ncD4rY$19a09726f5e42ea548147e3f241a4a34de2edba6dbe9d6a2559c6b20236304ca687e315515c86f458300c652325c6df9c17e5e610bc7b89161b49636b090dac3',
    'administrador'
),
(
    'Usuario Demo',
    'usuario@legalis.com',
    'scrypt:32768:8:1$jf1a9FasCrkwNGRw$6753d3afe3d970e0b56d2fc2cfc3ebd759f4ff8d243b756ad07865e4ca1eb3cba5d3682f647bd0e9cadc705200259e1f06234d941f5ce0b31072aaae3b2a1e8b',
    'usuario'
);
