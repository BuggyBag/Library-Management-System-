DROP SCHEMA IF EXISTS `biblioteca`;
CREATE SCHEMA `biblioteca`;
USE `biblioteca` ;



CREATE TABLE Empleado (
    empleadoID INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100),
    apellido VARCHAR(100),
    correo VARCHAR(100)
);


CREATE TABLE Seccion (
    seccionID INT PRIMARY KEY AUTO_INCREMENT,
    genero VARCHAR(100),
    numeroLibros INT,
    empleadoID INT, 
    FOREIGN KEY (empleadoID) REFERENCES empleado(empleadoID)
);


CREATE TABLE Libro (
    libroID INT PRIMARY KEY AUTO_INCREMENT,
    titulo VARCHAR(255),
    genero VARCHAR(100),
    autor VARCHAR(255),
    cantidad INT,
    seccionID INT, 
    FOREIGN KEY (seccionID) REFERENCES Seccion(seccionID)
);


CREATE TABLE Usuario(
    usuarioID INT PRIMARY KEY AUTO_INCREMENT,
    nombre VARCHAR(100),
    apellido VARCHAR(100),
    correo VARCHAR(100)
);


CREATE TABLE UsuarioTelefono(
    usuarioID INT,
    numeroTelefono VARCHAR(20) PRIMARY KEY,
     FOREIGN KEY (usuarioID) REFERENCES Usuario(usuarioID)
);


CREATE TABLE Prestamo (
    libroID INT, 
    usuarioID INT,
    fechaPrestamo DATE,
    fechaDevolucion DATE,
    fechaLimite DATE,
    cantidadLibros INT,
    FOREIGN KEY (libroID) REFERENCES Libro(libroID),
    FOREIGN KEY (usuarioID) REFERENCES Usuario(usuarioID)
);


-- Insertar datos en la tabla Empleado
INSERT INTO Empleado (empleadoID, nombre, apellido, correo) VALUES
(100, 'Pedro', 'García', 'pedro.garcia@example.com'),
(101, 'María', 'López', 'maria.lopez@example.com'),
(102, 'Carlos', 'Martínez', 'carlos.martinez@example.com'),
(103, 'Ana', 'Pérez', 'ana.perez@example.com'),
(104, 'Luis', 'Rodríguez', 'luis.rodriguez@example.com');

-- Insertar datos en la tabla Seccion
INSERT INTO Seccion (seccionID, genero, numeroLibros, empleadoID) VALUES
(1, 'Ficción', 120, 100),
(2, 'Ciencia', 75, 101),
(3, 'Historia', 50, 102),
(4, 'Matemáticas', 30, 103),
(5, 'Arte', 60, 104);

-- Insertar datos en la tabla Libro
INSERT INTO Libro (libroID, titulo, genero, autor, cantidad, seccionID) VALUES
(174359, 'To Kill a Mockingbird', 'Ficción', 'Harper Lee', 10, 1),
(489222, 'A Brief History of Time', 'Ciencia', 'Stephen Hawking', 8, 2),
(154237, 'The Art of War', 'Historia', 'Sun Tzu', 15, 3),
(531291, 'Calculus Made Easy', 'Matemáticas', 'Silvanus P. Thompson', 5, 4),
(732411, 'The Story of Art', 'Arte', 'E.H. Gombrich', 7, 5);

-- Insertar datos en la tabla Usuario
INSERT INTO Usuario (usuarioID, nombre, apellido, correo) VALUES
(984503, 'Miguel', 'Sánchez', 'miguel.sanchez@example.com'),
(237489, 'Lucía', 'Ramírez', 'lucia.ramirez@example.com'),
(109347, 'Andrés', 'Morales', 'andres.morales@example.com'),
(754031, 'Elena', 'Fernández', 'elena.fernandez@example.com'),
(314685, 'Pedro', 'Ortiz', 'pedro.ortiz@example.com');

-- Insertar datos en la tabla UsuarioTelefono
INSERT INTO UsuarioTelefono (usuarioID, numeroTelefono) VALUES
(984503, '123-456-7890'),
(237489, '234-567-8901'),
(237489, '894-126-8982'),
(109347, '345-678-9012'),
(754031, '456-789-0123'),
(314685, '567-890-1234'), 
(314685, '222-783-3789');


-- Insertar datos en la tabla Prestamo
INSERT INTO Prestamo (libroID, usuarioID, fechaPrestamo, fechaLimite, cantidadLibros) VALUES
(174359, 984503, '2024-11-01', '2024-11-20', 1),
(489222, 237489, '2024-11-02', '2024-11-21', 4),
(154237, 109347, '2024-11-03', '2024-11-22', 2),
(531291, 754031, '2024-11-04', '2024-11-23', 1),
(732411, 314685, '2024-11-05', '2024-11-24', 3);